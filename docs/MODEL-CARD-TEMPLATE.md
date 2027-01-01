# GenitalVision AI — model card template

> This is an unfilled template. It does not describe an existing model. The repository currently has no trained or validated diagnostic model.

## Model identity
- Model name/version:
- Training code commit:
- Weights checksum and controlled storage location:
- Date and responsible team:
- Clinical safety owner:

## Intended use
- Intended users:
- Intended setting:
- Intended patient population:
- Intended image types and anatomical scope:
- Intended outputs:
- Explicit exclusions and contraindications:

## Prohibited use
- Do not diagnose HPV infection or infer HPV status from appearance alone.
- Do not rule out malignancy, infection, or any other condition.
- Do not recommend treatment or defer care based on model output.
- Do not use outside the validated population, devices, image conditions, or workflow.
- Do not use as a standalone consumer self-diagnosis service.

## Data
- Dataset sources and sites:
- Ethics approvals and consent basis:
- Patient counts (not image counts alone):
- Label taxonomy and reference standards:
- Patient-level split method:
- External test cohort:
- Missingness and exclusions:
- Subgroup representation and limitations:

## Performance
Report confidence intervals and patient-level metrics for each prespecified class:
- Sensitivity and specificity
- Positive and negative predictive values at relevant prevalence
- AUROC and precision-recall metrics where appropriate
- Calibration and uncertainty
- Abstention rate and performance on abstained cases
- Inter-rater agreement and clinician baseline comparison
- Subgroup and external-site performance

## Human factors and safety
- How clinicians see and override results:
- Low-quality image behavior:
- Out-of-distribution detection:
- Abstention and urgent-referral logic:
- Known failure modes:
- Usability and automation-bias testing:
- Incident reporting and monitoring:

## Regulatory and lifecycle
- Regulatory assessment by target market:
- Security/privacy assessment:
- Versioning and change-control process:
- Drift monitoring and revalidation schedule:
- Rollback plan:

## Approval
No clinical release without documented sign-off from clinical, statistical, privacy/security, and regulatory owners.
