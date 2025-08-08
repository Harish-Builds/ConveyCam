import subprocess
from datetime import datetime
from openpyxl import Workbook, load_workbook
from openpyxl.drawing.image import Image as ExcelImage
from PIL import Image as PILImage
import os
import time

home_dir = os.path.expanduser("~")
image_dir = os.path.join(home_dir, "Documents", "images")
excel_file = os.path.join(home_dir, "Documents", "image_log.xlsx")

os.makedirs(image_dir, exist_ok=True)

if not os.path.exists(excel_file):
    wb = Workbook()
    ws = wb.active
    ws.title = "Log"
    ws.append(["Timestamp", "Captured Image"])
    wb.save(excel_file)

def capture_and_embed():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    image_filename = f"capture_{timestamp}.jpg"
    image_path = os.path.join(image_dir, image_filename)

    subprocess.run(["fswebcam", "-r", "640x480", "--no-banner", image_path])

    wb = load_workbook(excel_file)
    ws = wb["Log"]
    row = ws.max_row + 1
    ws.cell(row=row, column=1, value=timestamp)

    pil_img = PILImage.open(image_path)
    width, height = pil_img.size

    scale = 0.25
    img = ExcelImage(image_path)
    img.width = int(width * scale)
    img.height = int(height * scale)
    img.anchor = f"B{row}"

    ws.row_dimensions[row].height = img.height * 0.75 / 0.75

    ws.add_image(img)
    wb.save(excel_file)

    print(f"? Image captured and embedded in Excel: Row {row}")

print("?? Press Enter to capture and embed image. Ctrl+C to exit.")

try:
    while True:
        input()
        capture_and_embed()
except KeyboardInterrupt:
    print("?? Interrupted. Goodbye!")