# Model integration contract

## Current state
The repository does not contain a trained image model. The API exposes:
- `GET /health` — service and model state
- `GET /model/status` — whether an artifact is present and release approval is set
- `POST /analyze` — reserved route; returns HTTP 503 while the model is not ready

The route deliberately does not read, store, or log uploaded image bytes while disabled. Even if an arbitrary file is placed on the server, setting an environment variable alone does not implement inference: the exact model adapter is still required.

## Required before real inference
1. Supply the exact model artifact and its license/provenance.
2. Supply model framework/runtime and version, input tensor name and shape, color order, resize/crop method, pixel normalization, output tensor semantics, and a versioned label map.
3. Document training cohort, patient-level split, external validation, sensitivity/specificity, calibration, subgroup performance, and abstention behavior.
4. Obtain ethics/privacy review, consent, security assessment, retention/deletion policy, and clinical/regulatory sign-off for intended markets.
5. Implement and test a model-specific adapter. Do not infer label meanings from tensor positions or guess preprocessing.
6. Keep clinical release disabled until the responsible clinical safety owner approves it.

## Environment
- `GV_MODEL_PATH`: server-side path to the reviewed model artifact (not committed to Git).
- `GV_MODEL_RELEASE_APPROVED`: defaults to `false`; this flag alone never activates inference because the adapter is not implemented.
- `GV_CORS_ORIGINS`: comma-separated exact frontend origins. Configure explicitly in deployment.

## Privacy and safety
Genital images are highly sensitive personal data. Use TLS, authenticated access, strict authorization, rate limits, minimal retention, secure deletion, and access auditing before accepting real patient images. Never put model files, API keys, patient images, or credentials in the repository. The current web prototype remains local-only and does not upload images.
