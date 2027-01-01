# Architecture

## Target architecture (planned)

- Web: responsive TypeScript client (framework selection pending).
- Mobile: shared cross-platform client for Android and iOS (framework selection pending).
- Windows: desktop shell around the same web client (packaging choice pending).
- API: authenticated service with explicit consent and role-based access.
- Inference: isolated model-serving service; disabled until clinical validation.
- Data: encrypted, access-controlled storage only if a justified clinical workflow is approved.

## Current implementation

- `frontend/web/index.html`: standalone responsive Persian/English intake prototype.
- `backend/main.py`: FastAPI health endpoint only.
- No database, authentication, image upload endpoint, image storage, or inference endpoint is implemented.

## Data flow policy

The current frontend keeps image preview local in the browser. It makes no network request. Future image processing must have a documented purpose, informed consent, minimum necessary collection, encryption in transit and at rest, strict retention/deletion, and access audit. Avoid storing intimate images unless essential and approved.

## API scaffold

Run from `backend/`:

```bash
python -m venv .venv
# activate the virtual environment, then:
pip install -r requirements.txt
uvicorn main:app --reload
```

Health check: `GET /health`.
