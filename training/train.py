"""GenitalVision-Net research training scaffold.

This is not a clinically validated model. It does not download data, infer
diagnoses, or enable the GenitalVision API. Use only approved, locally stored
images and a reviewed manifest. All images from a patient stay in one split.
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from PIL import Image
from sklearn.model_selection import StratifiedGroupKFold
from torch import nn
from torch.utils.data import DataLoader, Dataset
from torchvision import models, transforms
from tqdm import tqdm

from validate_manifest import validate_manifest

LABELS = [
    "genital_warts",
    "hsv",
    "molluscum_contagiosum",
    "syphilis",
    "benign_anatomic_variant",
    "inflammatory_or_dermatologic",
    "neoplastic_or_premalignant",
    "normal",
    "uncertain_or_other",
]


def seed_everything(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


class ManifestDataset(Dataset):
    def __init__(self, frame: pd.DataFrame, root: Path, train: bool):
        self.frame = frame.reset_index(drop=True)
        self.root = root
        self.tf = transforms.Compose([
            transforms.Resize((256, 256)),
            transforms.RandomResizedCrop(224, scale=(0.85, 1.0)) if train else transforms.CenterCrop(224),
            transforms.RandomHorizontalFlip(p=0.5) if train else transforms.Lambda(lambda x: x),
            transforms.ColorJitter(brightness=0.08, contrast=0.08, saturation=0.04) if train else transforms.Lambda(lambda x: x),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
        ])

    def __len__(self):
        return len(self.frame)

    def __getitem__(self, idx):
        row = self.frame.iloc[idx]
        path = Path(row.image_path)
        if not path.is_absolute():
            path = self.root / path
        with Image.open(path) as im:
            image = self.tf(im.convert("RGB"))
        return image, int(row.label_id)


def make_splits(df: pd.DataFrame, seed: int):
    # Patient is the grouping unit: never split images from one patient.
    outer = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=seed)
    trainval_idx, test_idx = next(outer.split(df, df.label_id, groups=df.patient_id))
    trainval = df.iloc[trainval_idx].reset_index(drop=True)
    test = df.iloc[test_idx].reset_index(drop=True)
    inner = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=seed + 1)
    train_idx, val_idx = next(inner.split(trainval, trainval.label_id, groups=trainval.patient_id))
    return trainval.iloc[train_idx].reset_index(drop=True), trainval.iloc[val_idx].reset_index(drop=True), test


def evaluate(model, loader, device, criterion):
    model.eval()
    loss_sum, correct, total = 0.0, 0, 0
    with torch.no_grad():
        for x, y in loader:
            x, y = x.to(device), y.to(device)
            logits = model(x)
            loss_sum += criterion(logits, y).item() * y.size(0)
            correct += (logits.argmax(1) == y).sum().item()
            total += y.size(0)
    return {"loss": loss_sum / max(total, 1), "accuracy": correct / max(total, 1), "n_images": total}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True, help="CSV with image_path, patient_id, label")
    ap.add_argument("--image-root", default=".")
    ap.add_argument("--output", default="artifacts/genitalvision_net")
    ap.add_argument("--epochs", type=int, default=20)
    ap.add_argument("--batch-size", type=int, default=16)
    ap.add_argument("--lr", type=float, default=1e-4)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    seed_everything(args.seed)
    manifest_errors = validate_manifest(Path(args.manifest), Path(args.image_root))
    if manifest_errors:
        raise SystemExit("Manifest validation failed:\\n- " + "\\n- ".join(manifest_errors))
    df = pd.read_csv(args.manifest)
    required = {"image_path", "patient_id", "label"}
    missing = required - set(df.columns)
    if missing:
        raise SystemExit(f"Manifest missing columns: {sorted(missing)}")
    if df[list(required)].isna().any().any():
        raise SystemExit("Manifest contains missing path, patient_id, or label values.")
    unknown = sorted(set(df.label.astype(str)) - set(LABELS))
    if unknown:
        raise SystemExit(f"Unknown labels: {unknown}")
    counts = df.groupby("label").patient_id.nunique()
    too_small = counts[counts < 6]
    if len(too_small):
        raise SystemExit(
            "At least six distinct patients per represented class are required "
            "for this starter 5-fold split. Classes needing more patients: "
            + ", ".join(f"{k}={v}" for k, v in too_small.items())
        )

    label_to_id = {name: i for i, name in enumerate(LABELS)}
    df["label_id"] = df.label.map(label_to_id)
    train_df, val_df, test_df = make_splits(df, args.seed)
    root = Path(args.image_root)
    train_ds = ManifestDataset(train_df, root, True)
    val_ds = ManifestDataset(val_df, root, False)
    test_ds = ManifestDataset(test_df, root, False)
    train_loader = DataLoader(train_ds, batch_size=args.batch_size, shuffle=True, num_workers=2)
    val_loader = DataLoader(val_ds, batch_size=args.batch_size, shuffle=False, num_workers=2)
    test_loader = DataLoader(test_ds, batch_size=args.batch_size, shuffle=False, num_workers=2)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    weights = models.EfficientNet_B0_Weights.DEFAULT
    model = models.efficientnet_b0(weights=weights)
    model.classifier[1] = nn.Linear(model.classifier[1].in_features, len(LABELS))
    model.to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr)
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)

    best_val = float("inf")
    best_path = output / "best_research_checkpoint.pt"
    history = []
    for epoch in range(args.epochs):
        model.train()
        running, seen = 0.0, 0
        for x, y in tqdm(train_loader, desc=f"epoch {epoch + 1}/{args.epochs}"):
            x, y = x.to(device), y.to(device)
            optimizer.zero_grad(set_to_none=True)
            logits = model(x)
            loss = criterion(logits, y)
            loss.backward()
            optimizer.step()
            running += loss.item() * y.size(0)
            seen += y.size(0)
        val_metrics = evaluate(model, val_loader, device, criterion)
        record = {"epoch": epoch + 1, "train_loss": running / max(seen, 1), **{f"val_{k}": v for k, v in val_metrics.items()}}
        history.append(record)
        print(json.dumps(record))
        if val_metrics["loss"] < best_val:
            best_val = val_metrics["loss"]
            torch.save({
                "model_state_dict": model.state_dict(),
                "labels": LABELS,
                "architecture": "torchvision.efficientnet_b0",
                "seed": args.seed,
                "warning": "Research scaffold only; not clinically validated.",
            }, best_path)

    checkpoint = torch.load(best_path, map_location=device)
    model.load_state_dict(checkpoint["model_state_dict"])
    test_metrics = evaluate(model, test_loader, device, criterion)
    (output / "training_history.json").write_text(json.dumps(history, indent=2))
    (output / "locked_test_metrics.json").write_text(json.dumps(test_metrics, indent=2))
    (output / "label_map.json").write_text(json.dumps(label_to_id, indent=2))
    print("Locked test metrics:", json.dumps(test_metrics))
    print("Saved research checkpoint:", best_path)


if __name__ == "__main__":
    main()
