import cv2
cap = cv2.VideoCapture(0)
if not cap.isOpened(): raise SystemExit("Kamera açılmadı. Kamera izinlerini/indeksini kontrol edin.")
while True:
    ok, frame = cap.read()
    if not ok: break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 80, 160)
    cv2.imshow("Camera", frame)
    cv2.imshow("Live edges", edges)
    if cv2.waitKey(1) & 0xFF == ord('q'): break
cap.release(); cv2.destroyAllWindows()
