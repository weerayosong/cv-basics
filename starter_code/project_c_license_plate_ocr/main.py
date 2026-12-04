"""
Session 4 - Project C: License Plate OCR (ALPR)
Pipeline: Grayscale -> bilateralFilter(11, 17, 17) -> Canny(30, 200) ->
approxPolyDP(0.018 * peri) -> aspect ratio 2.0 < ratio < 5.5 and w > 90 ->
2x INTER_CUBIC upscale -> Otsu Threshold -> Tesseract --psm 7 + whitelist -> CSV log.
"""
import csv
from datetime import datetime
import os
import platform
import re
import cv2
import numpy as np
import pytesseract

if platform.system() == "Windows":
    default_win_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    if os.path.exists(default_win_path):
        pytesseract.pytesseract.tesseract_cmd = default_win_path

OUTPUT_CSV = os.path.join("output", "plates.csv")
OCR_CONFIG = "--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"


def create_sample_plate_image(path: str) -> None:
    """Create a synthetic car rear image with a clear rectangular plate for testing."""
    img = np.full((360, 640, 3), (70, 80, 95), dtype=np.uint8)
    cv2.rectangle(img, (180, 120), (460, 210), (245, 245, 245), -1)
    cv2.rectangle(img, (180, 120), (460, 210), (20, 20, 20), 4)
    cv2.putText(img, "AB1234", (208, 185), cv2.FONT_HERSHEY_SIMPLEX, 1.8, (15, 15, 15), 4, cv2.LINE_AA)
    cv2.imwrite(path, img)


def log_plate(plate_text: str) -> None:
    os.makedirs("output", exist_ok=True)
    file_exists = os.path.exists(OUTPUT_CSV)
    now = datetime.now()
    with open(OUTPUT_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Plate", "Date", "Time"])
        writer.writerow([plate_text, now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S")])


def detect_and_read_plate(img: np.ndarray):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    filtered = cv2.bilateralFilter(gray, 11, 17, 17)
    edges = cv2.Canny(filtered, 30, 200)

    contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)[:15]

    for cnt in contours:
        peri = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.018 * peri, True)
        if len(approx) == 4:
            x, y, w, h = cv2.boundingRect(approx)
            ratio = w / float(max(h, 1))
            if 2.0 < ratio < 5.5 and w > 90:
                plate_roi = gray[y : y + h, x : x + w]
                upscaled = cv2.resize(plate_roi, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)
                _, thresh = cv2.threshold(upscaled, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
                raw_text = pytesseract.image_to_string(thresh, lang="eng", config=OCR_CONFIG)
                clean_text = re.sub(r"[^A-Z0-9]", "", raw_text.upper())
                return (x, y, w, h), clean_text, thresh

    return None, "", None


def main():
    img_path = "sample_plate.jpg"
    if not os.path.exists(img_path):
        create_sample_plate_image(img_path)
        print(f"Generated synthetic test plate image: {img_path}")

    img = cv2.imread(img_path)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {img_path}")

    bbox, plate_text, thresh = detect_and_read_plate(img)
    output = img.copy()

    if bbox is not None:
        x, y, w, h = bbox
        cv2.rectangle(output, (x, y), (x + w, y + h), (0, 200, 0), 3)
        cv2.putText(
            output,
            plate_text or "UNREADABLE",
            (x, max(y - 10, 25)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 200, 0),
            2,
            cv2.LINE_AA,
        )
        if plate_text:
            log_plate(plate_text)
            print(f"Detected License Plate: {plate_text} (logged to {OUTPUT_CSV})")
        else:
            print("Plate contour found, but OCR returned empty text.")
    else:
        print("No rectangular license plate contour matched criteria.")

    cv2.imshow("Project C - ALPR Result", output)
    if thresh is not None:
        cv2.imshow("Plate ROI (2x + Otsu)", thresh)
    print("Press any key on an image window to close.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
