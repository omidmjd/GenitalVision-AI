import hashlib
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from validate_manifest import validate_manifest


class ManifestValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.image = self.root / "sample.bin"
        self.image.write_bytes(b"synthetic test bytes only")
        digest = hashlib.sha256(self.image.read_bytes()).hexdigest()
        rows = []
        for i in range(6):
            rows.append({
                "image_path": "sample.bin" if i == 0 else f"sample_{i}.bin",
                "patient_id": f"synthetic-patient-{i}",
                "label": "genital_warts",
                "image_sha256": digest if i == 0 else hashlib.sha256(f"file{i}".encode()).hexdigest(),
                "source_name": "synthetic-test",
                "source_url": "https://example.invalid/source",
                "license_code": "CC BY",
                "license_url": "https://creativecommons.org/licenses/by/4.0/",
                "attribution": "Synthetic test attribution",
                "third_party_content_excluded": "yes",
                "ai_training_allowed": "yes",
                "clinical_relevance_reviewed": "yes",
                "privacy_screened": "yes",
                "no_identifying_features": "yes",
                "adult_patient_confirmed": "yes",
                "label_evidence": "synthetic unit-test label",
                "reviewer": "test-reviewer",
                "approval_status": "approved",
            })
            if i > 0:
                (self.root / f"sample_{i}.bin").write_bytes(f"file{i}".encode())
        self.manifest = self.root / "manifest.csv"
        pd.DataFrame(rows).to_csv(self.manifest, index=False)

    def tearDown(self):
        self.temp.cleanup()

    def test_valid_synthetic_manifest_passes(self):
        self.assertEqual(validate_manifest(self.manifest, self.root), [])

    def test_noncommercial_license_is_rejected(self):
        frame = pd.read_csv(self.manifest, dtype=str).fillna("")
        frame.loc[0, "license_code"] = "CC BY-NC"
        frame.to_csv(self.manifest, index=False)
        errors = validate_manifest(self.manifest, self.root)
        self.assertTrue(any("not allowlisted" in e for e in errors))

    def test_missing_ai_permission_is_rejected(self):
        frame = pd.read_csv(self.manifest, dtype=str).fillna("")
        frame.loc[0, "ai_training_allowed"] = "no"
        frame.to_csv(self.manifest, index=False)
        errors = validate_manifest(self.manifest, self.root)
        self.assertTrue(any("AI-training permission" in e for e in errors))

    def test_unreviewed_privacy_is_rejected(self):
        frame = pd.read_csv(self.manifest, dtype=str).fillna("")
        frame.loc[0, "privacy_screened"] = "no"
        frame.to_csv(self.manifest, index=False)
        errors = validate_manifest(self.manifest, self.root)
        self.assertTrue(any("privacy screening" in e for e in errors))

    def test_hash_mismatch_is_rejected(self):
        frame = pd.read_csv(self.manifest, dtype=str).fillna("")
        frame.loc[0, "image_sha256"] = "0" * 64
        frame.to_csv(self.manifest, index=False)
        errors = validate_manifest(self.manifest, self.root)
        self.assertTrue(any("SHA-256 does not match" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
