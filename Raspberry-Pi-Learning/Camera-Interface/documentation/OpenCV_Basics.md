# OpenCV Basics

OpenCV is an open-source computer vision library used to acquire, process, and analyse images and video.

A digital image consists of pixels. A typical colour image has three colour components per pixel. OpenCV commonly uses BGR order (blue, green, red).

Images are represented as NumPy arrays, which support efficient multidimensional data operations.

## Functions used
- `cv2.imdecode()`: decodes encoded image bytes into an image array.
- `cv2.imshow()`: displays an image in a window.
- `cv2.waitKey()`: processes window events and checks keyboard input.
- `cv2.destroyAllWindows()`: closes OpenCV windows.
- `imutils.resize()`: resizes an image while maintaining its aspect ratio.
