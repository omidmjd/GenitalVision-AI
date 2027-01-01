# Clinical image collection protocol — template

**Do not recruit or collect images using this template until the responsible ethics committee and institution approve the complete protocol and consent materials.**

## Research question
Can an image model distinguish selected anogenital lesion categories in a carefully defined, consented cohort, and how does performance vary across sites, devices, and relevant patient subgroups?

## Study design
Prospective, observational, multi-site diagnostic image dataset. The protocol owner must specify the population, setting, recruitment period, sample-size rationale, reference standard, and follow-up.

## Eligibility
Define inclusion/exclusion criteria with clinical investigators. Avoid collecting images from people unable to provide valid consent unless a separately approved legal/ethical pathway exists. Do not include minors in the initial project unless there is a specific approved pediatric protocol.

## Consent and participant information
The approved consent must explain:
- sensitive nature of anogenital photographs;
- purpose of model development and intended research use;
- who can access images and metadata;
- storage country, security safeguards, retention and deletion;
- whether data may be shared with collaborators or published;
- withdrawal process and limits after irreversible de-identification or publication;
- no effect on care if the person declines;
- contact details for the study team and ethics body.

## Image capture
Use a standardized, institutionally managed capture protocol. Capture only the clinically necessary field. Avoid face, tattoos, identifying backgrounds, labels, screens, and unrelated body areas. Do not use personal messaging apps or public cloud drives. Store image files with random study identifiers; keep the re-identification key separately.

## Reference diagnosis
Record the reference standard and date. Depending on the condition, this may include specialist consensus, laboratory confirmation, histopathology, or documented follow-up. An image-only impression must be explicitly labelled as such and must not be treated as definitive ground truth.

## Annotation
At least two trained clinical reviewers independently annotate each image using the project ontology. Record confidence, visible region, image quality, differential diagnoses, and evidence source. Resolve disagreements through a documented adjudication process. Maintain versioned label definitions.

## Governance
Specify data controller/custodian, lawful basis, ethics approval ID, access roles, encryption, audit logging, incident response, retention schedule, secure deletion, data-sharing agreements, and cross-border transfer assessment.

## Statistical plan
Pre-specify patient-level sample-size calculations, split strategy, primary/secondary metrics, confidence intervals, subgroup analyses, calibration, missing-data handling, and external validation. Do not split images from the same patient across train and test sets.

## Sign-off checklist
- [ ] Ethics approval obtained
- [ ] Consent and participant information approved
- [ ] Privacy impact assessment completed
- [ ] Secure capture/storage workflow tested
- [ ] Data dictionary and label manual versioned
- [ ] Annotator training and adjudication plan approved
- [ ] Statistical analysis plan finalized
- [ ] Data access and retention roles assigned
