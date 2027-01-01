#!/usr/bin/env python3
"""Validate a locally stored, rights-reviewed GenitalVision-Net training manifest.

No network access and no image download. This validator checks local file
existence, SHA-256 integrity, conservative license allowlist, review approvals,
labels, and patient-level grouping metadata before training.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

import pandas as pd

LABELS = {
    "genital_warts", "hsv", "molluscum_contagiosum", "syphilis",
    "benign_anatomic_variant", "inflammatory_or_dermatologic",
    "neoplastic_or_premalignant", "normal", "uncertain_or_other",
}
ALLOWED_LICENSES = {"cc0", "cc-by"}
REQUIRED = {
    "image_path", "patient_id", "label", "image_sha256",
    "source_name", "source_url", "license_code", "license_url",
    "attribution", "third_party_content_excluded", "ai_training_allowed",
    "clinical_relevance_reviewed", "privacy_screened", "no_identifying_features", "adult_patient_confirmed", "label_evidence", "reviewer",
    "approval_status",
}


def yes(value: object) -> bool:
    return str(value or "").strip().lower() in {"yes", "true", "1"}


def normalize_license(value: object) -> str:
    value = str(value or "").strip().lower()
    value = value.replace("https://creativecommons.org/licenses/", "")
    value = value.replace("http://creativecommons.org/licenses/", "")
    value = value.strip("/")
    if value in {"by", "by/4.0", "by-4.0", "cc-by-4.0", "cc-by/4.0"}:
        return "cc-by"
    if value.startswith("by/"):
        return "cc-by"
    if value in {"cc0-1.0", "cc0 1.0", "cc-zero", "zero"}:
        return "cc0"
    return value.replace(" ", "-")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_manifest(manifest: Path, image_root: Path) -> list[str]:
    errors: list[str] = []
    if not manifest.is_file():
        return [f"Manifest not found: {manifest}"]
    frame = pd.read_csv(manifest, dtype=str).fillna("")
    missing = REQUIRED - set(frame.columns)
    if missing:
        return ["Missing required columns: " + ", ".join(sorted(missing))]
    if frame.empty:
        return ["Manifest contains no rows"]

    seen_hashes: dict[str, int] = {}
    for idx, row in frame.iterrows():
        line = idx + 2
        for field in ("patient_id", "image_path", "image_sha256", "source_name",
                      "source_url", "license_code", "license_url", "label_evidence", "reviewer"):
            if not str(row[field]).strip():
                errors.append(f"line {line}: {field} is required")

        if row["label"] not in LABELS:
            errors.append(f"line {line}: unsupported label {row['label']!r}")

        license_code = normalize_license(row["license_code"])
        if license_code not in ALLOWED_LICENSES:
            errors.append(f"line {line}: license {row['license_code']!r} is not allowlisted")
        if not yes(row["ai_training_allowed"]):
            errors.append(f"line {line}: explicit AI-training permission is not approved")
        if not yes(row["third_party_content_excluded"]):
            errors.append(f"line {line}: third-party content exclusion is not confirmed")
        if not yes(row["clinical_relevance_reviewed"]):
            errors.append(f"line {line}: clinical relevance review is not complete")
        if not yes(row["privacy_screened"]):
            errors.append(f"line {line}: privacy screening is not complete")
        if not yes(row["no_identifying_features"]):
            errors.append(f"line {line}: image may contain identifying features")
        if not yes(row["adult_patient_confirmed"]):
            errors.append(f"line {line}: adult patient status is not confirmed")
        if str(row["approval_status"]).strip().lower() != "approved":
            errors.append(f"line {line}: approval_status must be approved")
        if license_code == "cc-by" and not str(row["attribution"]).strip():
            errors.append(f"line {line}: CC BY requires attribution")

        raw_path = Path(row["image_path"])
        path = raw_path if raw_path.is_absolute() else image_root / raw_path
        if not path.is_file():
            errors.append(f"line {line}: image file not found: {path}")
            continue
        expected = str(row["image_sha256"]).strip().lower()
        if len(expected) != 64 or any(ch not in "0123456789abcdef" for ch in expected):
            errors.append(f"line {line}: image_sha256 must be a 64-character SHA-256 hex digest")
        elif sha256(path) != expected:
            errors.append(f"line {line}: image SHA-256 does not match manifest")

        if expected:
            if expected in seen_hashes:
                errors.append(
                    f"line {line}: duplicate image hash also appears on line {seen_hashes[expected]}"
                )
            else:
                seen_hashes[expected] = line

    if not frame.empty:
        per_label = frame.groupby("label")["patient_id"].nunique()
        for label, count in per_label.items():
            if count < 6:
                errors.append(f"class {label!r}: only {count} distinct patients; minimum is 6")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--image-root", default=Path("."), type=Path)
    args = parser.parse_args()
    errors = validate_manifest(args.manifest, args.image_root)
    if errors:
        print("MANIFEST REJECTED")
        for error in errors:
            print("- " + error)
        return 1
    print("MANIFEST PASSED: local files, hashes, labels, license fields and approvals checked.")
    print("This is an engineering gate, not legal clearance or clinical validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
