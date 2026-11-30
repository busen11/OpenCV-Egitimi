import cv2
from common import save
img = cv2.imread("outputs/01_shapes.png")
if img is None: raise SystemExit("Önce 01_create_image.py çalıştırın.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, binary = cv2.threshold(gray, 100, 255, cv2.THRESH_BINARY)
adaptive = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2)
save("03_binary.png", binary)
save("03_adaptive.png", adaptive)
cv2.imshow("Threshold", binary); cv2.imshow("Adaptive", adaptive)
cv2.waitKey(0); cv2.destroyAllWindows()
