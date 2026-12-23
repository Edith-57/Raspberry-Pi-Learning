import cv2

# Replace with the video-stream URL shown by your IP Webcam app.
url = "http://YOUR_PHONE_IP:PORT/video"

camera = cv2.VideoCapture(url)
if not camera.isOpened():
    raise RuntimeError("Could not open stream. Check the URL and IP Webcam server.")

width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Create an output video file for incoming frames.
writer = cv2.VideoWriter(
    "recorded_video.avi",
    cv2.VideoWriter_fourcc(*"XVID"),
    20.0,
    (width, height)
)

try:
    while True:
        ret, frame = camera.read()
        if not ret:
            print("Could not read a frame.")
            break

        writer.write(frame)
        cv2.imshow("IP Camera Recording", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):  # Press q to stop.
            break
finally:
    camera.release()
    writer.release()
    cv2.destroyAllWindows()
