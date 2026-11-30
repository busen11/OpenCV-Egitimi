import cv2
from common import save
img = cv2.imread("outputs/01_shapes.png")
if img is None:
    raise SystemExit("Önce 01_create_image.py çalıştırın.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
save("02_gray.png", gray)
save("02_hsv_visual.png", hsv)
cv2.imshow("Gray", gray)
cv2.imshow("HSV (visualized as BGR window)", hsv)
cv2.waitKey(0)
cv2.destroyAllWindows()
