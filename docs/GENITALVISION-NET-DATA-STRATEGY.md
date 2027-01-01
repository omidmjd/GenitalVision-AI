# GenitalVision-Net: dual-track data strategy

**Status:** planning and engineering scaffold; no model has been trained.

## Goal
Build an independently evaluated research model for anogenital lesion image triage research. The initial work runs on two parallel data tracks:
1. Public/externally hosted images whose individual source terms permit the intended research use.
2. A prospective clinical collection governed by institutional ethics approval, informed consent, privacy controls, and expert annotation.

The intended later clinical pathway is separate from research model development and requires external validation, clinical utility evaluation, security review, and applicable regulatory authorization.

## Scope and label ontology
Use a multi-class ontology with an explicit uncertain_or_other option. Candidate classes:
- genital_warts
- hsv
- molluscum_contagiosum
- syphilis
- benign_anatomic_variant
- inflammatory_or_dermatologic
- neoplastic_or_premalignant
- normal
- uncertain_or_other

Do not collapse clinically distinct diagnoses merely to balance class counts. A photograph alone is not sufficient ground truth for every diagnosis. Record the evidence supporting each label (e.g. clinician consensus, laboratory result, histopathology, or follow-up), and preserve uncertainty.

## Track A — public data
Candidate discovery starting points (not blanket permission to reuse):
- STI Atlas: https://stiatlas.org/ — educational anogenital image resource; confirm access conditions, image-level rights, attribution, and research/redistribution restrictions before downloading.
- Danderm: https://danderm-pdv.is.kkh.dk/atlas/index.html — inspect dataset terms and whether any images are relevant to the target anatomy/labels.
- DermNet dermatology image dataset: https://dermnetnz.org/dermatology-image-dataset — the curated AI dataset is licensed commercially; request terms and pricing. Do not scrape the public website as a substitute for a dataset licence.
- DermNet-derived Hugging Face mirrors are discovery leads only. A dataset card's declared licence does not necessarily establish rights in the original images. Verify provenance and rights for every source image before use.
- LAION Derm 00: https://huggingface.co/datasets/laion/laion-derm-00 — only per-item CC0 and plain CC BY samples are candidates under this project's conservative allowlist; all other licence classes are excluded.

For every imported source, maintain a source register with: source name, exact URL/version, date accessed, image-level licence, permitted purpose, attribution, consent/ethics status if known, redistribution permission, commercial-use permission, and approval reviewer. Exclude an image if provenance or permission is unclear. Do not upload third-party images to this GitHub repository.

## Track B — clinical data
Before recruitment or collection:
1. Obtain approval from the responsible institutional research ethics committee and any required local authority.
2. Use an approved informed-consent form that explicitly covers sensitive genital images, AI research, storage location, retention period, access, withdrawal limits, and possible publication.
3. Do not collect images through this public GitHub repository or ordinary chat. Use an institutionally approved encrypted capture and transfer workflow.
4. Remove direct identifiers and metadata; retain the linkage key separately under institutional control. Do not promise that image de-identification alone makes intimate images anonymous.
5. Record only the minimum clinical metadata needed for the approved research question.
6. Establish role-based access, encryption in transit and at rest, audit logs, retention/deletion schedules, incident response, and a data access committee.
7. Obtain expert labels independently from at least two qualified reviewers, adjudicate disagreements, and record the diagnostic evidence.

## Dataset design and leakage prevention
- The patient, not the image, is the unit of splitting. All images from one person must remain in one split.
- Keep a locked external test cohort from a different site or time period when feasible.
- Report class counts by patient and image; document missingness and exclusions.
- Assess image quality, device/site, anatomical site, skin tone representation, age range, sex/gender variables only where ethically justified, and potential confounders.
- Do not use synthetic augmentation to inflate validation/test sample sizes.
- Augmentation is applied only to training images and must preserve clinically relevant morphology.
- No claim of diagnostic accuracy is allowed until a pre-specified, patient-level evaluation has been completed.

## Training scaffold
train.py expects a CSV manifest with columns: image_path, patient_id, label. Paths must point to locally approved data; the script does not download images. The starter script uses patient-grouped folds and is an engineering baseline, not a validated medical model.

## Release gates
1. Data rights and ethics documented.
2. Annotation protocol and adjudication completed.
3. Patient-level train/validation/test split frozen.
4. Model trained reproducibly and evaluated on untouched test data.
5. Calibration, subgroup performance, failure modes, and external validation reported.
6. Security/privacy and clinical/regulatory review completed before any clinical-facing deployment.

## Research context
- A 2025 study evaluated deep-learning systems on common anogenital conditions and describes a 33-condition image collection and external validation: https://www.nature.com/articles/s43856-025-01144-7
- An earlier proof-of-concept study reported only 261 images across herpes, warts, and condylomas, illustrating the small-data challenge: https://analesranm.es/revista/2022/139_03/13903_rev07

These studies inform scope and methodology; their images are not assumed to be reusable by this project.


## Licence audit update (2027-01-01)
The following restrictions were checked against the source pages:
- STI Atlas states that its images are free to download for teaching, asks users not to redistribute or alter them, and does not grant an explicit AI-training licence. Therefore do not use STI Atlas images to train, validate, or test GenitalVision-Net unless the rights holder grants written permission for this exact use. It may be used as a clinical education/reference resource within its stated terms.
- DermNet's freely viewable/watermarked website images are not eligible for AI training. DermNet's image licence expressly prohibits using website images for AI training/testing. Its separate AI dataset is paid and requires a specific licence; do not scrape the website.
- LAION Derm 00 is a candidate source only at the individual-sample level. Its dataset card identifies CC0, CC BY, and CC BY-SA samples; preserve per-image licence_code, licence_url, and attribution. Exclude samples with third-party/reproduced material or unclear provenance. The dataset is dermatology-wide, not an anogenital-specific labelled dataset, so clinical relevance and diagnosis must be independently reviewed.
- LAION Derm 01 contains NC and/or ND samples; exclude it from any commercial-intent or model-release pipeline unless a separate rights review confirms the exact permitted use. Do not assume that a dataset being downloadable makes every sample reusable.
- DermaLit-140k has a small open image tier and a per-item licence field. For the initial permissive subset, retain only samples explicitly marked plain CC BY after checking the source article and attribution record. Exclude NC/ND and all metadata-only/copyright-restricted samples from image training. Most open-tier figures are not clinical photographs, so filter image type and manually review relevance.

### Source links and checks
- STI Atlas image-use statement: https://stiatlas.org/SearchAtlas.aspx
- DermNet AI-training prohibition: https://dermnetnz.org/image-licence
- DermNet separate paid AI dataset: https://dermnetnz.org/dermatology-image-dataset
- LAION Derm 00 per-item CC0/BY/BY-SA terms: https://huggingface.co/datasets/laion/laion-derm-00
- LAION Derm 01 NC/ND warning: https://huggingface.co/datasets/laion/laion-derm-01
- DermaLit-140k open tier and per-item licence details: https://huggingface.co/datasets/laion/DermaLit-140k

**Operational rule:** No images are committed to this GitHub repository. Store only source URLs, licence evidence, attribution, labels, and hashes in a controlled manifest. Download only samples whose rights have been checked and whose terms permit the intended research/training use. The clinical track remains protocol-only until ethics approval and consent are in place. No patient images are to be sent through ChatGPT, public GitHub, or ordinary messaging.


## Metadata-only candidate filter

A starter filter is available at `training/prepare_public_dataset.py`. It reads a locally exported metadata CSV and writes a metadata review queue; it does **not** download, open, copy, or upload image files.

Example (run from the `training/` directory):

```bash
python prepare_public_dataset.py --source laion-derm-00 --input /secure/path/laion_metadata.csv --output /secure/path/laion_review_queue.csv
python prepare_public_dataset.py --source dermalit-140k --input /secure/path/dermalit_metadata.csv --output /secure/path/dermalit_review_queue.csv
python -m unittest test_prepare_public_dataset.py
```

The LAION Derm 00 filter keeps only CC0 and plain CC BY metadata rows pre-tagged as dermatology and clinical modality; CC BY-SA is excluded as a conservative project rule. If a content_type field is present, only clinical_photo is retained. A keyword prefilter also requires a genital/anogenital term in the caption or article metadata; this may miss relevant cases and cannot establish diagnosis. The DermaLit filter keeps only plain CC BY clinical-photo rows and rejects rows marked `terms_restrict_ai`. Both filters flag likely third-party/reprint notices. These are conservative metadata prefilters, not legal clearance: every retained sample still needs source-article review, rights-holder/provenance verification, human clinical relevance review, and an approved diagnosis label. The output queue must be stored outside the public repository. The script's output is not a training manifest and must never be fed directly into model training.


## Mandatory pre-training manifest gate

Before any model training, run:

```bash
cd training
python -m pip install pandas
python validate_manifest.py --manifest /secure/path/approved_manifest.csv --image-root /secure/path/approved_images
python -m unittest -v test_prepare_public_dataset.py test_validate_manifest.py
```

The training entry point also invokes this validator and stops if any row lacks a permitted CC0/plain CC BY licence, source URL, licence URL, explicit AI-training approval, third-party exclusion review, clinical relevance review, label evidence, reviewer approval, local image file, or matching SHA-256 digest. Each represented class must have at least six distinct patient-group IDs for the starter split. Use pseudonymous patient-group IDs generated and held under institutional governance; never put names, dates of birth, contact details, or the re-identification key in the manifest or repository.

The validator tests use synthetic byte strings only; they are software tests, not patient data and not evidence that a real dataset is licensed or clinically suitable. The validator is a conservative engineering gate, not legal advice or clinical validation.


Privacy gate: for this initial research cohort, include adults only. Each image must be manually screened for identifiable features, and the reviewer must confirm privacy screening and absence of identifying features before approval. Do not infer adulthood from appearance; use a permitted source record or exclude the sample if adult status cannot be confirmed. The project will not collect or use images of minors in this initial cohort.
