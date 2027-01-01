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
- LAION Derm datasets: https://huggingface.co/datasets/laion/laion-derm-01 — image-level licence and attribution fields must be preserved; NC/ND samples are unsuitable for commercial use and some forms of redistribution.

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
