# YOLOv26 Detection Web

A complete object-detection website based on YOLOv26.

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Open `http://127.0.0.1:8000`.

## Features
- Upload image and set confidence threshold
- Run detection with `YOLOv26n`
- Visualized boxes + detection metadata output

## API
- `POST /api/detect` multipart: `file`, optional `conf`
- `GET /health`

## Deploy
- Docker-based deploy supported (`Dockerfile` + `render.yaml`)
- For Render: connect repo and create Blueprint deployment
