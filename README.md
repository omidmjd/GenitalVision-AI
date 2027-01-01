# GenitalVision AI

**AI-assisted genital lesion assessment — research prototype**

GenitalVision AI is a cross-platform project concept for clinician-supervised assessment of genital skin lesions. Its intended scope includes genital warts (condyloma acuminata) and differential diagnoses such as molluscum contagiosum, pearly penile papules, Fordyce spots, skin tags, inflammatory dermatoses, and lesions that require in-person assessment.

> **Medical safety:** This repository currently contains an interface prototype and software scaffolding only. It does not contain a trained or validated diagnostic model. It must not estimate HPV probability, rule out disease, or be used to make treatment decisions. A clinician must assess lesions; suspicious, changing, ulcerated, pigmented, or bleeding lesions may require biopsy or other evaluation.

## Project targets

- Responsive web application (initial prototype)
- Android and iOS clients (planned)
- Windows desktop client (planned)
- Clinician workflow and structured report (planned)
- Image-analysis model only after lawful, consented, expert-labelled data and independent validation

## Repository layout

- `frontend/web/` — responsive Persian/English prototype
- `backend/` — API scaffold (no image storage or inference enabled)
- `docs/` — architecture, clinical safety, and validation plan
- `mobile/`, `desktop/` — future client implementation notes

## Run the web prototype

Open `frontend/web/index.html` in a modern browser. No server or internet connection is required. Image preview is local to the browser and is not uploaded.

## Development status

See [docs/ROADMAP.md](docs/ROADMAP.md), the [dataset and annotation protocol](docs/DATASET-ANNOTATION-PROTOCOL.md), the [GenitalVision-Net dual-track data strategy](docs/GENITALVISION-NET-DATA-STRATEGY.md), the [clinical collection protocol template](docs/CLINICAL-COLLECTION-PROTOCOL-TEMPLATE.md), and the [model card template](docs/MODEL-CARD-TEMPLATE.md). The initial EfficientNet-B0 research training scaffold is in [training/](training/). It requires approved local data and does not enable API inference. All AI inference and patient-data workflows remain disabled until clinical, privacy, security, and regulatory requirements are met.

## License

No license has been granted yet. All rights reserved by the repository owner unless a license file is added.
