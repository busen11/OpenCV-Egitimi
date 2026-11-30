# OpenCV Uygulamalı Eğitim

Python ve OpenCV ile temel görüntü işleme. Örnekler kendi oluşturdukları görseller üzerinde çalışır; harici görsel şart değildir.

## Kurulum
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate | Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## Örnekleri çalıştırma
```bash
python src/01_create_image.py
python src/02_color_spaces.py
python src/03_threshold.py
python src/04_edges.py
python src/05_contours.py
python src/06_webcam.py  # webcam varsa
```

## Eğitim başlıkları
- Görüntü, piksel, çözünürlük ve renk kanalları
- BGR/RGB/HSV ve gri ton
- Threshold ve maskeleme
- Gaussian blur ve Canny kenar bulma
- Kontur ve bounding rectangle
- Kamera görüntüsü, FPS kavramı, klavye ile çıkış

Her script çıktı görsellerini `outputs/` klasörüne kaydeder. Kamera script'i `q` tuşuyla kapanır.
