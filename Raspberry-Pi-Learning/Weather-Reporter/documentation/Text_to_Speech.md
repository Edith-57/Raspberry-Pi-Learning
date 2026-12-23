# Text-to-Speech

Text-to-Speech (TTS) converts written text into spoken audio.

The Day 11 course material introduces eSpeak as the speech synthesis program. Python builds a text weather report and passes it to eSpeak using the `subprocess` module.

## Installation on Raspberry Pi OS
```bash
sudo apt-get update
sudo apt-get install espeak
```

## Python example
```python
import subprocess

report = "The weather in Chennai is clear."
subprocess.run(["espeak", report], check=False)
```

`subprocess.run()` launches eSpeak. Audio is played through the system's configured audio output.

Speech output requires eSpeak and a working audio configuration. The weather report can still be displayed if eSpeak is unavailable.
