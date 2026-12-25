# Technical Notes

## Pipeline

Webcam frame → grayscale conversion → Haar Cascade face detection → largest
face region → resize to 64 × 64 → normalize pixel values to [0, 1] →
Mini-XCEPTION inference → seven output scores → most frequent class over a
30-face-sample decision window → corresponding MP3 playback.

## Haar Cascade

`haarcascade_frontalface_default.xml` is the pretrained OpenCV face detector.
It detects face-like image patterns; it does not classify expressions.

## CNN / Mini-XCEPTION

`cnn.py` contains several architecture definitions, including `mini_XCEPTION`.
The selected HDF5 file stores a serialized trained model. The inspected
`_mini_XCEPTION.102-0.66.hdf5` model declares an input shape of
`(None, 64, 64, 1)`. The other supplied model declares `(None, 48, 48, 1)`.

## Why the original script was adapted

- The original references Raspberry Pi/Linux file paths and launches `mpg123`.
  This version uses paths relative to the project folder and `pygame` for audio.
- The original loop can stall when no face is found because it continues before
  incrementing its frame counter. This version keeps the loop responsive.
- The original can reach the audio-selection code before a label exists if no
  face was detected. This version only selects an alert after collecting valid
  face predictions.
- The adapted version uses the most frequent prediction in a 30-sample window
  to reduce reactions to a single fluctuating frame. This is a small
  implementation change, not a claim of improved model accuracy.

## Testing status

The files have been organised and the Windows script has been prepared.
Runtime validation still needs to be performed on the user's Windows laptop
with Python 3.10, the required packages, and a working webcam/audio device.
