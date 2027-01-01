# Clinical safety and intended-use boundaries

## Current status
The repository is a software and interface prototype. It has no trained model, no validated image classifier, and no diagnostic function. The web prototype does not transmit or persist selected images.

## Intended future use
A clinician-supervised decision-support tool to help organize visual assessment of external genital skin lesions and differential diagnoses. It is not intended to replace examination, history, laboratory testing, histopathology, or clinician judgement.

## Important limitations
- Appearance alone may not reliably distinguish genital warts from benign anatomical variants, infections, inflammatory disease, or premalignant/malignant lesions.
- A negative model output must never be used to rule out disease or defer care.
- A model must be able to abstain when image quality, lesion type, or confidence is inadequate.
- HPV testing is not a general confirmatory test for visible genital warts; diagnostic pathways must be defined by qualified clinicians and applicable guidelines.
- Ulceration, bleeding, pigmentation, induration, rapid growth, treatment failure, or diagnostic uncertainty require clinician assessment and may warrant biopsy.

## Safety requirements before any clinical use
1. Clinical lead and documented intended-use statement.
2. Ethics approval and lawful, consented dataset provenance.
3. Expert annotation and adjudication.
4. Patient-level separation of training, validation, and test datasets.
5. External and prospective validation, including subgroup analyses.
6. Calibration, uncertainty estimation, and safe abstention.
7. Human factors/usability testing and clinician override.
8. Privacy-by-design, encryption, access control, audit, retention and deletion.
9. Regulatory assessment for each market.
10. Post-market monitoring and incident response if deployed.

## Prohibited behavior in this prototype
Do not display a probability of HPV, a definitive diagnosis, a treatment plan, or reassurance that a lesion is benign. Do not upload intimate images to an unreviewed service.
