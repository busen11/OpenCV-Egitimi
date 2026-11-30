import cv2
from common import save
img = cv2.imread("outputs/01_shapes.png")
if img is None: raise SystemExit("Önce 01_create_image.py çalıştırın.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blur, 50, 150)
save("04_edges.png", edges)
cv2.imshow("Canny edges", edges)
cv2.waitKey(0); cv2.destroyAllWindows()
