from __future__ import annotations

from pathlib import Path
from typing import Any

from ultralytics import YOLO

MODEL_NAME = "yolo26n.pt"


class Detector:
    def __init__(self) -> None:
        self._model = YOLO(MODEL_NAME)

    def detect(self, image_path: Path, conf: float = 0.25) -> dict[str, Any]:
        results = self._model.predict(
            source=str(image_path),
            conf=conf,
            verbose=False,
            device="cpu",
        )
        result = results[0]
        plotted = result.plot()
        boxes = []
        if result.boxes is not None:
            xyxy = result.boxes.xyxy.cpu().tolist()
            cls = result.boxes.cls.cpu().tolist()
            confs = result.boxes.conf.cpu().tolist()
            for i in range(len(xyxy)):
                class_idx = int(cls[i])
                boxes.append(
                    {
                        "label": result.names[class_idx],
                        "confidence": round(float(confs[i]), 4),
                        "bbox": [round(float(v), 2) for v in xyxy[i]],
                    }
                )

        return {
            "plotted": plotted,
            "boxes": boxes,
            "speed": result.speed,
        }


detector = Detector()
