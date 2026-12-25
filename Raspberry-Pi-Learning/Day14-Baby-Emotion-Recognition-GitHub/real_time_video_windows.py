"""
Day 14 - Baby Emotion Recognition & Alert System
Windows adaptation of the Pantech Raspberry Pi demo.

This is an educational facial-expression demo, not a reliable baby monitor.
It must never replace direct adult supervision or medical/emergency care.
"""

from collections import Counter
from pathlib import Path
import sys
import time

import cv2
import numpy as np
import pygame
from tensorflow.keras.models import load_model

ROOT = Path(__file__).resolve().parent
FACE_MODEL_PATH = ROOT / "haarcascade_files" / "haarcascade_frontalface_default.xml"
EMOTION_MODEL_PATH = ROOT / "models" / "_mini_XCEPTION.102-0.66.hdf5"
AUDIO_DIR = ROOT / "audio"

# Keep the class order used by the original Pantech program.
EMOTIONS = ["sad", "disgust", "scared", "happy", "cry", "surprised", "neutral"]

AUDIO_FILES = {
    "happy": "Happy Flute Ringtone.mp3",
    "sad": "Sad.mp3",
    "cry": "Cry Ringtone.mp3",
    "scared": "Scary Ringtones.mp3",
    "surprised": "Surprise RingTone.mp3",
    "disgust": "Disgusting ringtones.mp3",
    "neutral": "Relaxing Nature Ringtone.mp3",
}

CAMERA_INDEX = 0
FRAME_WIDTH = 500
WINDOW_NAME = "Day 14 - Facial Expression Demo"
FRAMES_PER_DECISION = 30
MIN_CONFIDENCE = 0.0  # Set higher (e.g. 0.45) to suppress low-confidence labels.


def check_required_files():
    required = [FACE_MODEL_PATH, EMOTION_MODEL_PATH]
    required.extend(AUDIO_DIR / filename for filename in AUDIO_FILES.values())
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    if missing:
        print("Missing required project files:")
        for item in missing:
            print(f"  - {item}")
        raise FileNotFoundError("Restore the missing files in the project folders.")


def main():
    check_required_files()

    face_detector = cv2.CascadeClassifier(str(FACE_MODEL_PATH))
    if face_detector.empty():
        raise RuntimeError("OpenCV could not load the Haar cascade XML file.")

    print("Loading pretrained Mini-XCEPTION model...")
    model = load_model(str(EMOTION_MODEL_PATH), compile=False)
    print("Model input:", model.input_shape)
    print("Model output:", model.output_shape)

    # The selected Pantech model is expected to accept 64x64 grayscale images
    # and return seven class scores.
    if tuple(model.input_shape[1:]) != (64, 64, 1):
        raise ValueError(
            f"Unexpected model input shape {model.input_shape}; "
            "this script is configured for 64x64 grayscale input."
        )
    if int(model.output_shape[-1]) != len(EMOTIONS):
        raise ValueError(
            f"Model returns {model.output_shape[-1]} classes, "
            f"but {len(EMOTIONS)} labels are configured."
        )

    pygame.mixer.init()
    camera = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)
    if not camera.isOpened():
        camera.release()
        pygame.mixer.quit()
        raise RuntimeError(
            "Could not open camera. Close other camera apps or change CAMERA_INDEX."
        )

    decision_predictions = []
    last_label = "No face detected"
    last_confidence = 0.0
    print("Camera started. Press Q in the video window to quit.")

    try:
        while True:
            ok, frame = camera.read()
            if not ok or frame is None:
                print("Camera frame could not be read.")
                break

            height, width = frame.shape[:2]
            if width > FRAME_WIDTH:
                scale = FRAME_WIDTH / float(width)
                frame = cv2.resize(frame, (FRAME_WIDTH, int(height * scale)))

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_detector.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )

            current_label = "No face detected"
            if len(faces) > 0:
                # Select the largest detected face, as in the course example.
                x, y, w, h = max(faces, key=lambda box: box[2] * box[3])
                roi = gray[y:y + h, x:x + w]
                roi = cv2.resize(roi, (64, 64))
                roi = roi.astype("float32") / 255.0
                roi = np.expand_dims(roi, axis=-1)
                roi = np.expand_dims(roi, axis=0)

                predictions = model.predict(roi, verbose=0)[0]
                class_index = int(np.argmax(predictions))
                confidence = float(predictions[class_index])
                current_label = EMOTIONS[class_index]

                last_label = current_label
                last_confidence = confidence
                decision_predictions.append(current_label)

                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 200, 0), 2)
                cv2.putText(
                    frame,
                    f"{current_label} ({confidence:.2f})",
                    (x, max(20, y - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.65,
                    (0, 200, 0),
                    2
                )
            else:
                # Count frames even when no face is detected, avoiding the
                # infinite-loop behaviour in the original course code.
                cv2.putText(
                    frame, "No face detected", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2
                )

            cv2.putText(
                frame,
                f"Valid face samples: {len(decision_predictions)}/{FRAMES_PER_DECISION}",
                (10, frame.shape[0] - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1
            )
            cv2.imshow(WINDOW_NAME, frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord("q"):
                break

            if len(decision_predictions) >= FRAMES_PER_DECISION:
                chosen_label, count = Counter(decision_predictions).most_common(1)[0]
                ratio = count / len(decision_predictions)
                print(
                    f"Window result: {chosen_label} "
                    f"({count}/{len(decision_predictions)} samples; {ratio:.0%})"
                )

                if ratio >= MIN_CONFIDENCE:
                    audio_path = AUDIO_DIR / AUDIO_FILES[chosen_label]
                    try:
                        pygame.mixer.music.load(str(audio_path))
                        pygame.mixer.music.play()
                        # Keep the preview brief and allow the video window to
                        # remain responsive while audio plays.
                        audio_start = time.monotonic()
                        while pygame.mixer.music.get_busy() and time.monotonic() - audio_start < 5:
                            if cv2.waitKey(50) & 0xFF == ord("q"):
                                return
                        pygame.mixer.music.stop()
                    except pygame.error as exc:
                        print(f"Audio playback error: {exc}")

                decision_predictions.clear()

    finally:
        camera.release()
        cv2.destroyAllWindows()
        pygame.mixer.quit()
        print("Camera and audio resources released.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped by user.")
    except Exception as error:
        print(f"\nERROR: {error}")
        sys.exit(1)
