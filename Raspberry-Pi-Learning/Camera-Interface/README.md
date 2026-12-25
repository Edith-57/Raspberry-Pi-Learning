# Camera Interface – Day 12

This project covers USB cameras, mobile IP cameras, Raspberry Pi camera modules, and introductory OpenCV image/video operations.
I have personally done the project with mobile IP cammera and left the other methods for future reference.

## Practical completed
The IP camera display program was run on a laptop using an Android phone with the IP Webcam application. The phone and laptop should be reachable on the same local network.

## Requirements
- Python 3
- Android phone with IP Webcam
- `opencv-python`, `numpy`, and `imutils`

Install:
```bash
python -m pip install opencv-python numpy imutils
```

## Run
1. Start the server in the IP Webcam app.
2. Note the phone's IP address and port.
3. Update the URL in `source_code/ipcam.py`.
4. Run `python source_code/ipcam.py`.
5. Press `q` to close the display.

## Included examples
- `ipcam.py`: repeated snapshot display from the phone.
- `ipcam_capture.py`: reference example for saving snapshots.
- `ipcam_record.py`: reference example for recording the video stream.

## Testing status
- IP camera display: tested on laptop with Android IP Webcam.
- Snapshot and recording examples: included for later practice; not yet tested.
- Raspberry Pi camera: not physically tested; no Pi camera module was used.

## Camera interfaces
USB cameras connect directly through USB. IP cameras provide image/video data over a network. Raspberry Pi camera modules connect to the Pi camera interface using a ribbon cable.
