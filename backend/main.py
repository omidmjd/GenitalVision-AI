"""GenitalVision AI API scaffold.

No image upload, storage, diagnosis, or model inference is enabled.
Do not deploy with patient data until privacy, security, and clinical reviews
are complete.
"""
from fastapi import FastAPI

app = FastAPI(
    title="GenitalVision AI API",
    version="0.1.0",
    description="Research prototype API scaffold; diagnostic inference is disabled.",
)

@app.get("/health")
def health():
    return {"status": "ok", "project": "GenitalVision AI", "diagnostic_model": "not_available"}
