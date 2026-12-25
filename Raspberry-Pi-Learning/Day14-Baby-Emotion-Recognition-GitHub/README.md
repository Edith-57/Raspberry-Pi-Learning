# Baby Facial-Expression Recognition & Audio Demo

A Pantech Day 14 learning project adapted from its Raspberry Pi/Linux demonstration to run on a Windows laptop using a webcam.

## Overview

The application captures webcam frames, detects a face with OpenCV's Haar Cascade, preprocesses the face as a 64 × 64 grayscale image, and passes it to a pretrained Mini-XCEPTION model. It selects the most frequent predicted class across a window of 30 valid face samples and plays the corresponding MP3 file.

The seven configured labels are: `sad`, `disgust`, `scared`, `happy`, `cry`, `surprised`, `neutral`.

## Processing pipeline

```text
Webcam → Haar Cascade face detection → grayscale + 64 × 64 resize
       → normalisation → pretrained Mini-XCEPTION → expression label
       → majority vote over 30 face samples → MP3 alert
```

## Run on Windows

Recommended environment: 64-bit Python 3.10. Dependencies are pinned in `requirements.txt`.

1. Create and activate a virtual environment:

   ```bat
   py -3.10 -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies:

   ```bat
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. Run the application:

   ```bat
   python real_time_video_windows.py
   ```

   Alternatively, use `run_project.bat` after setting up the environment. Press **Q** in the webcam window to quit.

## Project contents

- `real_time_video_windows.py` — Windows webcam inference and audio playback.
- `cnn.py` — CNN architecture definitions supplied with the course.
- `models/` — two supplied pretrained HDF5 models. The application uses the 64 × 64 `_mini_XCEPTION.102-0.66.hdf5` model.
- `haarcascade_files/` — OpenCV face-detection cascade.
- `audio/` — seven supplied MP3 alert sounds.
- `documentation/TECHNICAL_NOTES.md` — implementation notes and Windows adaptations.

## Testing status

The Windows adaptation was successfully launched on a laptop using Python 3.10.11 and TensorFlow 2.10.1. Webcam expression predictions and audio playback worked, but expression classification was not consistently accurate. This is an observational test, not a formal accuracy evaluation. The project has not been tested on a physical Raspberry Pi.

## Limitations and responsible use

This is an educational facial-expression classification demonstration. A predicted facial-expression label is not proof of a person's actual emotional state. Performance can vary with lighting, camera angle, movement, occlusion, and differences between the model's training data and the person being observed. Do not use this project as a medically validated baby monitor, emergency alert system, or substitute for direct adult supervision.

## Attribution

Based on the Day 14 Baby Emotion Recognition & Alert System learning material from Pantech. The Windows launcher and adaptation are provided for learning and local experimentation.
