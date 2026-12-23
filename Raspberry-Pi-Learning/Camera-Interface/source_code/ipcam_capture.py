import urllib.request
import cv2
import numpy as np

# Replace with the snapshot URL shown by your IP Webcam app.
url = "http://YOUR_PHONE_IP:PORT/shot.jpg"

for i in range(5):
    with urllib.request.urlopen(url, timeout=5) as response:
        image_data = np.frombuffer(response.read(), dtype=np.uint8)

    frame = cv2.imdecode(image_data, cv2.IMREAD_COLOR)
    if frame is not None:
        cv2.imwrite(f"image{i}.jpg", frame)  # Save the captured image.
        print(f"Saved image{i}.jpg")
