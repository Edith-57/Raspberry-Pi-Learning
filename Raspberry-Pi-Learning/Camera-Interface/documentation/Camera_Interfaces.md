# Camera Interfaces

## USB camera
A USB camera connects directly to a computer or Raspberry Pi through USB. OpenCV can access it with `cv2.VideoCapture()` and a device index such as `0`.

## IP camera
An IP camera provides image or video data over an IP network. In this practical, an Android phone runs the IP Webcam server and the laptop receives data over Wi-Fi.

- `/shot.jpg` requests one still image.
- `/video` provides a continuous video stream.

The actual IP address, port, and endpoints depend on the app configuration.

## Raspberry Pi camera
A dedicated camera module connects to the Raspberry Pi camera connector using a ribbon cable. The course examples demonstrate preview, image capture, and video recording.
