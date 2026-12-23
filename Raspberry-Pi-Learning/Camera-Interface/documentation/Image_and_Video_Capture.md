# Image and Video Capture

An image is a single frame. `cv2.imwrite("image.jpg", frame)` saves an image array to a file.

A video is a sequence of frames displayed at a particular frame rate. FPS means frames per second; 30 FPS means 30 frames are displayed each second.

`cv2.VideoWriter()` creates an output video. `writer.write(frame)` adds each frame. Call `writer.release()` when finished to finalise the file.

The snapshot example repeatedly requests `/shot.jpg` and saves the returned images. The recording example opens the `/video` stream and writes its frames to an AVI file. URL and codec support can vary by phone app and system.
