import unittest

from prepare_public_dataset import candidate, norm_license


class PublicDatasetFilterTests(unittest.TestCase):
    def test_license_normalization(self):
        self.assertEqual(norm_license("https://creativecommons.org/licenses/by/4.0/"), "cc-by")
        self.assertEqual(norm_license("CC BY-SA"), "cc-by-sa")
        self.assertEqual(norm_license("CC BY-NC"), "cc-by-nc")

    def test_laion_clinical_cc_by_is_candidate(self):
        row = {"license_code": "CC BY", "derm_match": "1",
               "modalities": "clinical, histopathology", "caption": "Clinical photograph of genital warts"}
        self.assertTrue(candidate(row, "laion-derm-00")[0])

    def test_laion_nc_is_rejected(self):
        row = {"license_code": "CC BY-NC", "derm_match": "1", "modalities": "clinical"}
        self.assertFalse(candidate(row, "laion-derm-00")[0])

    def test_dermalit_ai_restricted_is_rejected(self):
        row = {"license": "CC BY", "image_type": "clinical photograph",
               "terms_restrict_ai": "True"}
        self.assertFalse(candidate(row, "dermalit-140k")[0])

    def test_dermalit_plain_cc_by_clinical_is_candidate(self):
        row = {"license": "CC BY", "image_type": "clinical photograph",
               "terms_restrict_ai": "False", "image_type": "clinical photograph", "body_site": "genital skin"}
        self.assertTrue(candidate(row, "dermalit-140k")[0])

    def test_third_party_reprint_is_rejected(self):
        row = {"license_code": "CC BY", "derm_match": "1",
               "modalities": "clinical", "caption": "Genital wart, reprinted with permission"}
        self.assertFalse(candidate(row, "laion-derm-00")[0])

    def test_laion_share_alike_is_rejected_for_simpler_rights(self):
        row = {"license_code": "CC BY-SA", "derm_match": "1", "modalities": "clinical"}
        self.assertFalse(candidate(row, "laion-derm-00")[0])

    def test_laion_non_clinical_content_type_is_rejected(self):
        row = {"license_code": "CC BY", "derm_match": "1",
               "modalities": "clinical", "content_type": "histopathology"}
        self.assertFalse(candidate(row, "laion-derm-00")[0])

    def test_laion_missing_content_type_is_rejected(self):
        row = {"license_code": "CC BY", "derm_match": "1",
               "modalities": "clinical", "caption": "Clinical photograph of genital warts"}
        ok, reason = candidate(row, "laion-derm-00")
        self.assertFalse(ok)
        self.assertEqual(reason, "content_type_missing_or_not_clinical_photo")

    def test_laion_explicit_clinical_photo_is_candidate(self):
        row = {"license_code": "CC BY", "derm_match": "1",
               "modalities": ["clinical"], "content_type": "clinical_photo",
               "caption": "Clinical photograph of genital warts"}
        self.assertTrue(candidate(row, "laion-derm-00")[0])

    def test_unrelated_body_site_is_not_queued(self):
        row = {"license_code": "CC BY", "derm_match": "1",
               "modalities": "clinical", "content_type": "clinical_photo",
               "caption": "Clinical photograph of facial acne"}
        self.assertFalse(candidate(row, "laion-derm-00")[0])


if __name__ == "__main__":
    unittest.main()
