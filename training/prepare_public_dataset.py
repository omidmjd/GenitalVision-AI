#!/usr/bin/env python3
"""Filter public dermatology dataset METADATA into a review queue.

This script never downloads, copies, opens, or uploads image files. It reads a
CSV metadata export and writes candidate metadata rows only. Every candidate
still requires human rights/provenance review and clinical relevance review.
"""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

ALLOWED_LAION = {"cc0", "cc-by"}
GENITAL_TERMS = re.compile(r"genital|anogenital|penis|penile|vulva|vulvar|vaginal|scrot|perianal|anal\s+(?:lesion|wart)|condylom|hpv|herpes simplex|molluscum contagiosum", re.IGNORECASE)

THIRD_PARTY_RE = re.compile(
    r"reprint(?:ed)?|adapt(?:ed)? with permission|courtesy of|used with permission|"
    r"copyright (?:belongs|held)|©\s", re.IGNORECASE
)


def truthy(value: object) -> bool:
    return str(value or "").strip().lower() in {"1", "true", "yes", "y", "restricted"}


def norm_license(value: object) -> str:
    value = str(value or "").strip().lower()
    value = value.replace("https://creativecommons.org/licenses/", "")
    value = value.replace("http://creativecommons.org/licenses/", "")
    value = value.strip("/")
    value = re.sub(r"/(?:[0-9.]+)$", "", value)
    value = value.replace("_", "-").replace(" ", "-")
    if value in {"by", "by-sa", "by-nc", "by-nd", "by-nc-sa", "by-nc-nd"}:
        value = "cc-" + value
    aliases = {"cc-by-4.0": "cc-by", "cc-by-sa-4.0": "cc-by-sa",
               "cc0-1.0": "cc0", "cc-zero": "cc0"}
    return aliases.get(value, value)


def has_third_party_notice(row: dict[str, str]) -> bool:
    text = " ".join(str(row.get(k, "")) for k in
                    ("caption", "caption_title", "copyright", "attribution", "mentions"))
    return bool(THIRD_PARTY_RE.search(text))


def candidate(row: dict[str, str], source: str) -> tuple[bool, str]:
    license_value = row.get("license_code") or row.get("license") or ""
    lic = norm_license(license_value)

    if source == "laion-derm-00":
        if lic not in ALLOWED_LAION:
            return False, "license_not_in_CC0_or_plain_CC_BY_allowlist"
        if str(row.get("derm_match", "")).strip() not in {"1", "1.0", "true", "True"}:
            return False, "not_prefiltered_as_dermatology"
        modalities = row.get("modalities", "")
        if isinstance(modalities, (list, tuple)):
            modality_text = " ".join(str(item) for item in modalities).lower()
        else:
            modality_text = str(modalities).lower()
        if "clinical" not in modality_text:
            return False, "not_prefiltered_as_clinical_modality"
        content_type = str(row.get("content_type", "")).strip().lower()
        if content_type and content_type != "clinical_photo":
            return False, "content_type_not_clinical_photo"
    elif source == "dermalit-140k":
        if lic != "cc-by":
            return False, "not_plain_CC_BY"
        if truthy(row.get("terms_restrict_ai")):
            return False, "source_terms_restrict_AI"
        image_type = str(row.get("image_type", "")).lower().replace("_", " ")
        if "clinical" not in image_type:
            return False, "not_prefiltered_as_clinical_photo"
    else:
        raise ValueError(f"Unsupported source: {source}")

    searchable_text = " ".join(str(row.get(k, "")) for k in
                             ("caption", "caption_title", "label", "mentions", "title",
                              "abstract", "keywords", "conditions", "diagnosis", "body_site",
                              "figure_label"))
    if not GENITAL_TERMS.search(searchable_text):
        return False, "no_genital_relevance_keyword_for_manual_queue"

    if has_third_party_notice(row):
        return False, "possible_third_party_material_manual_rights_check_required"

    return True, "candidate_only_manual_rights_and_clinical_review_required"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True,
                        choices=("laion-derm-00", "dermalit-140k"))
    parser.add_argument("--input", required=True, type=Path,
                        help="Locally exported metadata CSV; not an image directory")
    parser.add_argument("--output", required=True, type=Path,
                        help="Candidate metadata CSV; do not commit patient or image data")
    args = parser.parse_args()

    if not args.input.is_file():
        parser.error(f"Metadata CSV not found: {args.input}")
    args.output.parent.mkdir(parents=True, exist_ok=True)

    kept = 0
    seen = 0
    with args.input.open("r", newline="", encoding="utf-8-sig") as src, \
         args.output.open("w", newline="", encoding="utf-8") as dst:
        reader = csv.DictReader(src)
        if not reader.fieldnames:
            parser.error("Input CSV has no header")
        extra = ["genitalvision_candidate", "filter_reason", "human_review_status"]
        writer = csv.DictWriter(dst, fieldnames=list(reader.fieldnames) + extra)
        writer.writeheader()
        for row in reader:
            seen += 1
            ok, reason = candidate(row, args.source)
            row["genitalvision_candidate"] = "yes" if ok else "no"
            row["filter_reason"] = reason
            row["human_review_status"] = "pending" if ok else "excluded_by_metadata_filter"
            writer.writerow(row)
            kept += int(ok)

    print(f"Rows examined: {seen}; candidates for manual review: {kept}")
    print("No image files were downloaded or copied. Candidate status is not permission or diagnosis.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
