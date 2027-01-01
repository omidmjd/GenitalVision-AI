"""GenitalVision AI API — safe model-integration scaffold.

Image inference is deliberately disabled until a specific model, preprocessing
contract, label map, privacy controls, and clinical validation are approved.
This API does not store or log submitted images.
"""
import os
from pathlib import Path
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

PROJECT = "GenitalVision AI"
MODEL_PATH = os.getenv("GV_MODEL_PATH", "").strip()
MODEL_RELEASE_APPROVED = os.getenv("GV_MODEL_RELEASE_APPROVED", "false").lower() == "true"
MAX_IMAGE_BYTES = 10 * 1024 * 1024
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}

app = FastAPI(
    title="GenitalVision AI API",
    version="0.2.0",
    description="Research integration scaffold. Clinical image inference is disabled by default.",
)

# Restrict CORS to the deployed frontend origin in production.
origins = [x.strip() for x in os.getenv("GV_CORS_ORIGINS", "").split(",") if x.strip()]
if origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=False,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )


def model_state():
    configured = bool(MODEL_PATH and Path(MODEL_PATH).is_file())
    enabled = configured and MODEL_RELEASE_APPROVED
    return {
        "configured": configured,
        "release_approved": MODEL_RELEASE_APPROVED,
        "inference_enabled": enabled,
        "status": "ready_for_review" if configured and not enabled else (
            "enabled" if enabled else "model_not_installed"
        ),
    }


@app.get("/health")
def health():
    state = model_state()
    return {"status": "ok", "project": PROJECT, "model": state}


@app.get("/model/status")
def get_model_status():
    """Return model deployment state; never expose filesystem paths or secrets."""
    return model_state()


@app.post("/analyze")
async def analyze_image(image: UploadFile = File(...)):
    """Reserved inference route.

    It intentionally refuses uploads until a validated, approved model-serving
    implementation is installed. No image bytes are read or persisted here.
    """
    state = model_state()
    if not state["inference_enabled"]:
        raise HTTPException(
            status_code=503,
            detail={
                "code": "MODEL_NOT_READY",
                "message": (
                    "Image analysis is unavailable. A model artifact, its exact "
                    "preprocessing/label contract, security review, and clinical "
                    "release approval are required."
                ),
                "model_status": state["status"],
            },
        )
    # Do not silently run an arbitrary ONNX/PT file. The approved model adapter
    # must be implemented for the exact model contract before enabling this route.
    raise HTTPException(
        status_code=501,
        detail={
            "code": "INFERENCE_ADAPTER_NOT_IMPLEMENTED",
            "message": "The approved model-specific inference adapter is not installed.",
        },
    )
