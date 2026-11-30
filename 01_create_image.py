import cv2
import numpy as np
from common import save

# 400x600 boyutlarında siyah bir BGR görsel oluştur
img = np.zeros((400, 600, 3), dtype=np.uint8)
cv2.rectangle(img, (40, 40), (260, 220), (0, 255, 0), -1)
cv2.circle(img, (420, 150), 80, (255, 0, 0), -1)  # BGR: mavi
cv2.line(img, (50, 300), (550, 300), (0, 0, 255), 8)
cv2.putText(img, "OpenCV", (180, 370), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255,255,255), 3)
save("01_shapes.png", img)
cv2.imshow("Shapes", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
