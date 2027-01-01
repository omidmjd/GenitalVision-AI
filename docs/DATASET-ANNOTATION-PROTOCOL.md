# Dataset and expert-annotation protocol

## Purpose and status
This document defines a research protocol for a future clinician-supervised image model. It is not permission to collect images. No intimate clinical images may be collected, uploaded, or processed until the responsible institution has approved the protocol, lawful basis, consent materials, security controls, and retention schedule.

## Governance before collection
- Appoint a clinical lead (dermatology and/or urology), data-protection lead, statistician, and research coordinator.
- Obtain ethics committee/IRB approval and confirm local legal requirements in every collection location.
- Use explicit, informed, documented consent for the intended research use of intimate images; explain limits of withdrawal after irreversible de-identification or publication.
- Do not collect images from minors in this initial project.
- Do not collect images through public forms, personal messaging accounts, or consumer cloud storage.
- Store consent records separately from image data. Assign random study IDs; never put names, dates of birth, phone numbers, or medical-record numbers in filenames or metadata.
- Define access by role, encryption, audit logging, backup, retention, deletion, breach response, and data-sharing agreements before first enrolment.

## Inclusion and exclusion
The clinical protocol must define eligibility and anatomical scope before recruitment. Exclude images with uncertain consent, identifiable faces/tattoos or embedded identifiers that cannot be safely removed, insufficient clinical provenance, or uncertain patient linkage. Record exclusions and reasons without retaining unnecessary identifiers.

## Image acquisition
Use a standardized, institution-approved photography protocol. Capture clinically relevant views only, avoid unnecessary exposure, use consistent lighting and focus, include a scale only if approved, and avoid backgrounds or objects that identify the person. Preserve the original securely; create a de-identified research copy. Record device category, image quality, anatomical-site category, and acquisition setting as coded metadata. Do not infer identity, ethnicity, or other sensitive traits from images.

## Label taxonomy
A qualified clinician should assign one primary assessment and any applicable secondary labels from a prespecified taxonomy:
- Condyloma acuminatum (clinically suspected/confirmed; specify basis)
- Molluscum contagiosum
- Benign anatomical variants (e.g., pearly penile papules, Fordyce spots)
- Acrochordon / skin tag
- Inflammatory or other infectious dermatosis
- Other specified diagnosis
- Indeterminate / insufficient information
- Suspicious lesion requiring in-person specialist assessment / histopathology

Do not label HPV status from appearance alone. Separate lesion morphology from laboratory-confirmed HPV status. Record the reference standard and evidence source (clinical follow-up, laboratory result where relevant, histopathology, or expert consensus); do not treat a single visual opinion as ground truth.

## Annotation and adjudication
- At least two independent qualified annotators review each case while blinded to each other's labels and model outputs.
- A third senior clinician adjudicates disagreements using a documented rule set.
- Record confidence and whether the image is adequate; permit an indeterminate label.
- Keep annotation guidance versioned. Measure inter-rater agreement and report disagreement rather than silently forcing consensus.
- Include clinically important mimics and difficult/ambiguous cases; avoid a dataset containing only textbook examples.

## Data splitting and leakage prevention
Split by patient, never by image. Keep all images and visits from one patient in a single partition. Prefer temporal and site-separated external test cohorts. Freeze the test set before model development. Deduplicate near-identical images and prevent augmentation variants from crossing partitions.

## Required dataset documentation
Publish an internal data sheet describing source sites, recruitment, consent, inclusion/exclusion, label definitions, reference standards, missingness, image quality, subgroup coverage, known limitations, and permitted uses. Do not publish intimate images or re-identifiable metadata.

## Release gate
No dataset ingestion into a model pipeline until governance approval is documented. No diagnostic output until independent external and prospective clinical validation and regulatory review are complete.
