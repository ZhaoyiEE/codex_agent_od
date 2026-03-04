from __future__ import annotations

import imghdr
import uuid
from pathlib import Path

import cv2
import numpy as np
from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.detector import detector

BASE_DIR = Path(__file__).resolve().parent.parent
MEDIA_DIR = BASE_DIR / "media"
UPLOAD_DIR = MEDIA_DIR / "uploads"
RESULT_DIR = MEDIA_DIR / "results"

for p in (UPLOAD_DIR, RESULT_DIR):
    p.mkdir(parents=True, exist_ok=True)

ALLOWED_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
MAX_FILE_BYTES = 10 * 1024 * 1024
MAX_SIDE = 1280

app = FastAPI(title="YOLOv26 Detector")
app.mount("/media", StaticFiles(directory=str(MEDIA_DIR)), name="media")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "app" / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "app" / "templates"))


@app.get("/", response_class=HTMLResponse)
async def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("index.html", {"request": request})


@app.on_event("startup")
async def startup_event() -> None:
    detector.warmup()


@app.post("/api/detect")
async def detect_image(
    file: UploadFile = File(...),
    conf: float = Form(0.25),
) -> JSONResponse:
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_SUFFIXES:
        raise HTTPException(status_code=400, detail="Unsupported file format")

    data = await file.read()
    if len(data) > MAX_FILE_BYTES:
        raise HTTPException(status_code=400, detail="File too large (>10MB)")

    ext = imghdr.what(None, h=data)
    if ext not in {"jpeg", "png", "bmp", "webp"}:
        raise HTTPException(status_code=400, detail="Invalid image content")

    uid = uuid.uuid4().hex
    upload_path = UPLOAD_DIR / f"{uid}{suffix}"
    result_path = RESULT_DIR / f"{uid}.jpg"

    arr = np.frombuffer(data, dtype=np.uint8)
    image = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if image is None:
        raise HTTPException(status_code=400, detail="Unable to decode image")
    h, w = image.shape[:2]
    if max(h, w) > MAX_SIDE:
        scale = MAX_SIDE / float(max(h, w))
        image = cv2.resize(image, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(upload_path), image)

    try:
        output = detector.detect(upload_path, conf=conf)
        cv2.imwrite(str(result_path), output["plotted"])
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f"Detection failed: {exc}") from exc

    inference_ms = round(float(output["speed"].get("inference", 0.0)), 2)

    return JSONResponse(
        {
            "originalUrl": f"/media/uploads/{upload_path.name}",
            "annotatedUrl": f"/media/results/{result_path.name}",
            "detections": output["boxes"],
            "inferenceMs": inference_ms,
            "model": "YOLOv26n",
        }
    )


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
