from pathlib import Path
import cv2

OUT = Path("outputs")
OUT.mkdir(exist_ok=True)

def save(name, image):
    path = OUT / name
    if not cv2.imwrite(str(path), image):
        raise RuntimeError(f"Görsel kaydedilemedi: {path}")
    print(f"Kaydedildi: {path.resolve()}")
