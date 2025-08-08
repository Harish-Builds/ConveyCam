# PiCapture Trigger

PiCapture Trigger is a Raspberry Pi–based image capture and logging system, typically used for conveyor belt food processing or other industrial automation tasks.  
It uses a USB webcam to capture an image when an input signal (or manual trigger) is received, and logs each capture in an Excel file with an embedded thumbnail.

## Features

- **USB Camera Capture** – Uses `fswebcam` to capture images from a connected webcam.
- **Timestamped Logging** – Each capture is saved with a precise timestamp.
- **Excel Integration** – Captured images are embedded into an Excel file (`image_log.xlsx`) alongside their timestamps.
- **Organized Storage** – Images are stored in a dedicated `Documents/images` folder.
- **Scalable** – Easily adaptable for conveyor belt inspection, quality control, or machine vision applications.

## Requirements

### Hardware
- Raspberry Pi (any model with USB ports)
- USB Webcam
- Optional: External input trigger (sensor, GPIO signal, etc.)

### Software / Python Libraries
Install dependencies:
```bash
sudo apt install fswebcam
pip install pillow openpyxl
```

## How It Works

1. When triggered (currently via pressing Enter in the terminal), the system:
   - Captures an image from the USB camera.
   - Saves it in the `~/Documents/images` directory.
   - Logs the capture timestamp in `~/Documents/image_log.xlsx`.
   - Embeds the image thumbnail into the corresponding Excel row.
2. The Excel log provides both a time record and a quick visual reference for each capture.

## Usage

1. Connect your USB camera to the Raspberry Pi.
2. Run the script:
   ```bash
   python3 demo.py
   ```
3. Press **Enter** to capture and log an image.
4. Press **Ctrl+C** to exit.

## File Structure

```
Documents/
│
├── images/                # Captured images
│   ├── capture_2025-08-08_22-15-30.jpg
│   └── ...
│
└── image_log.xlsx          # Excel log with timestamps and embedded images
```

## Future Enhancements
- GPIO signal trigger for automatic capture on high signal.
- Integration with OpenCV for real-time object detection.
- Cloud upload for remote monitoring.
- Adjustable image resolution and scaling in Excel.

## License
This project is released under the MIT License.
