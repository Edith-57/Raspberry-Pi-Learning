import urllib.request
import cv2
import numpy as np
import imutils

# Replace with the snapshot URL shown by your IP Webcam app.
url = "http://YOUR_PHONE_IP:PORT/shot.jpg"

while True:
    imgPath = urllib.request.urlopen(url, timeout=5)
    imgNp = np.array(bytearray(imgPath.read()), dtype=np.uint8)  # Convert bytes to an array.
    img = cv2.imdecode(imgNp, cv2.IMREAD_COLOR)  # Decode image data for OpenCV.

    if img is None:
        continue

    img = imutils.resize(img, width=450)
    cv2.imshow("IP Camera", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):  # Press q to exit.
        break

cv2.destroyAllWindows()
