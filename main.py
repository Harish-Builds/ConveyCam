import subprocess
from datetime import datetime
from openpyxl import Workbook, load_workbook
from openpyxl.drawing.image import Image as ExcelImage
from PIL import Image as PILImage
import os
import time
import RPi.GPIO as GPIO

home_dir = os.path.expanduser("~")
image_dir = os.path.join(home_dir, "Documents", "images")
excel_file = os.path.join(home_dir, "Documents", "data_log.xlsx")
video_device = "/dev/video0"

os.makedirs(image_dir, exist_ok=True)

if not os.path.exists(excel_file):
    wb = Workbook()
    ws = wb.active
    ws.title = "data_log"
    ws.append(["Timestamp", "Captured Image"])
    wb.save(excel_file)

input_pin = 17
GPIO.setmode(GPIO.BCM)
GPIO.setup(input_pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

def capture_and_embed():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    image_filename = f"capture_{timestamp}.jpg"
    image_path = os.path.join(image_dir, image_filename)

    if not os.path.exists(video_device):
        print(f"? Video device {video_device} not found.")
        return

    try:

        subprocess.run([
            "ffmpeg", "-f", "video4linux2", "-i", video_device,
            "-vframes", "1", image_path, "-y"
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        if not os.path.exists(image_path):
            print(f"?? Image not captured: {image_path}")
            return

        wb = load_workbook(excel_file)
        ws = wb["data_log"]
        row = ws.max_row + 1
        ws.cell(row=row, column=1, value=timestamp)

        pil_img = PILImage.open(image_path)
        width, height = pil_img.size

        scale = 0.25
        img = ExcelImage(image_path)
        img.width = int(width * scale)
        img.height = int(height * scale)
        img.anchor = f"B{row}"

        ws.row_dimensions[row].height = img.height
        ws.add_image(img)
        wb.save(excel_file)

        print(f"? Image captured and embedded in Excel: Row {row}")

    except Exception as e:
        print(f"? Error during capture or embedding: {e}")

print("?? Waiting for GPIO input on pin 17...")

try:
    while True:
        if GPIO.input(input_pin) == GPIO.HIGH:
            capture_and_embed()
            time.sleep(0.5)  # Debounce delay
            while GPIO.input(input_pin) == GPIO.HIGH:
                time.sleep(0.1)
except KeyboardInterrupt:
    print("?? Interrupted by user.")
finally:
    GPIO.cleanup()
    print("?? GPIO cleaned up.")