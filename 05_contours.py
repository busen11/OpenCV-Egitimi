import cv2
from common import save
img = cv2.imread("outputs/01_shapes.png")
if img is None: raise SystemExit("Önce 01_create_image.py çalıştırın.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, mask = cv2.threshold(gray, 20, 255, cv2.THRESH_BINARY)
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
annotated = img.copy()
for c in contours:
    if cv2.contourArea(c) < 100: continue
    x, y, w, h = cv2.boundingRect(c)
    cv2.rectangle(annotated, (x,y), (x+w,y+h), (0,255,255), 2)
    cv2.putText(annotated, f"area={int(cv2.contourArea(c))}", (x, max(20,y-8)), cv2.FONT_HERSHEY_SIMPLEX, .5, (255,255,255), 1)
save("05_contours.png", annotated)
cv2.imshow("Contours", annotated)
cv2.waitKey(0); cv2.destroyAllWindows()
