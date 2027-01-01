"""Research-only adapter for HehealthVision/PenileScreen-ViT.

This reproduces the upstream ViT-B16 architecture and preprocessing. It is not
a clinically validated diagnostic system. Model weights are fetched from the
upstream Hugging Face repository and are never committed to this repository.
"""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Any

MODEL_REPO = "HehealthVision/PenileScreen-ViT"
MODEL_FILENAME = "PenileScreen_ViT.h5"
IMAGE_SIZE = 224
# Names follow the upstream implementation. "HPV" is not proof of HPV infection.
LABELS = ("HPV-associated wart pattern", "HSV pattern", "Syphilis pattern")


@lru_cache(maxsize=1)
def _load_model() -> Any:
    # Optional heavyweight dependencies are imported only when inference is requested.
    import tensorflow as tf
    from tensorflow.keras.layers import Dense, Flatten
    from vit_keras import vit
    from huggingface_hub import hf_hub_download

    configured_path = os.getenv("GV_MODEL_PATH", "").strip()
    if configured_path:
        weights_path = Path(configured_path)
        if not weights_path.is_file():
            raise RuntimeError("GV_MODEL_PATH does not point to a readable model file")
    else:
        revision = os.getenv("GV_HF_REVISION", "").strip() or None
        downloaded = hf_hub_download(
            repo_id=MODEL_REPO,
            filename=MODEL_FILENAME,
            revision=revision,
        )
        weights_path = Path(downloaded)

    base = vit.vit_b16(
        image_size=IMAGE_SIZE,
        activation="softmax",
        pretrained=True,
        include_top=False,
        pretrained_top=False,
    )
    model = tf.keras.Sequential([
        base,
        Flatten(),
        Dense(len(LABELS), activation="softmax"),
    ])
    model.load_weights(str(weights_path))
    return model


def predict_image_bytes(image_bytes: bytes) -> dict[str, Any]:
    """Predict from in-memory image bytes; no image is written to disk."""
    import numpy as np
    from PIL import Image
    from io import BytesIO

    with Image.open(BytesIO(image_bytes)) as source:
        image = source.convert("RGB").resize((IMAGE_SIZE, IMAGE_SIZE))
        batch = np.expand_dims(np.asarray(image, dtype=np.float32), axis=0) / 255.0

    probabilities = _load_model().predict(batch, verbose=0)[0]
    if len(probabilities) != len(LABELS):
        raise RuntimeError("Model output count does not match the reviewed label map")
    scores = {label: round(float(score), 6) for label, score in zip(LABELS, probabilities)}
    best_index = int(np.argmax(probabilities))
    return {
        "research_label": LABELS[best_index],
        "model_score": round(float(probabilities[best_index]), 6),
        "class_scores": scores,
        "model": MODEL_REPO,
        "disclaimer": (
            "Research-only output. Scores are not calibrated disease probabilities "
            "and must not be used for diagnosis, treatment, or reassurance."
        ),
    }
