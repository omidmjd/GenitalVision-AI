# Development roadmap

## Phase 0 — repository and safe prototype
- [x] Create repository structure and project scope
- [x] Responsive Persian/English web intake prototype
- [x] Structured clinical history, symptom checklist, local image validation, and printable visit summary
- [x] Explicit no-inference status and local-only privacy messaging
- [x] Local-only image preview; no upload or persistence
- [x] API health-check scaffold; inference disabled

## Phase 1 — requirements and governance
- [ ] Define intended use, users, exclusions, and clinical workflow with clinicians
- [ ] Obtain ethics approval and consent language before collecting clinical images
- [ ] Complete privacy impact assessment, threat model, retention/deletion policy
- [ ] Determine medical-device and software regulatory obligations in each target market

## Phase 2 — dataset
- [x] Draft consent-first dataset and expert-annotation protocol (approval still required before collection)
- [ ] Source images only with documented lawful basis and explicit consent where required
- [ ] Expert labels with adjudication; include mimics and important dangerous differentials
- [ ] Record acquisition device, body-site category, image quality, and relevant metadata safely
- [ ] Patient-level split to prevent leakage; external test cohort from separate sites
- [ ] Assess representation across skin tones, age groups, and clinical settings

## Phase 3 — model research
- [ ] Establish clinician baseline and non-AI comparator
- [x] Add unfilled model-card template and clinical release criteria
- [ ] Train detection/classification models on approved de-identified data
- [ ] Calibrate probabilities; evaluate sensitivity, specificity, PPV, NPV, AUROC and subgroup performance
- [ ] Define abstention/uncertainty behavior and urgent referral triggers
- [ ] Independent external validation and prospective silent evaluation

## Phase 4 — product
- [ ] Authenticated clinician workspace and role-based access
- [ ] Encrypted transfer/storage, audit logging, retention and deletion controls
- [ ] Secure API and model-serving environment
- [ ] Mobile clients (Android/iOS) and Windows desktop packaging
- [ ] Accessibility, localization, usability and penetration testing

## Release gate
No diagnostic probability, clinical recommendation, or public clinical deployment until the model has independent clinical validation, regulatory review where applicable, and approval by the clinical safety owner.
