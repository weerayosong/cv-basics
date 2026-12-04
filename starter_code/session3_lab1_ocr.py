"""
Session 3 - Lab 1: Tesseract OCR with Preprocessing Pipeline
(BGR -> Grayscale -> GaussianBlur -> Otsu Threshold -> pytesseract --psm 6).
"""
import os
import platform
import cv2
import numpy as np
import pytesseract

# Uncomment and adjust on Windows if Tesseract is not in PATH:
if platform.system() == "Windows":
    default_win_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    if os.path.exists(default_win_path):
        pytesseract.pytesseract.tesseract_cmd = default_win_path


def create_sample_text_image(path: str) -> None:
    """Create a synthetic document image for testing OCR."""
    canvas = np.full((220, 620, 3), 255, dtype=np.uint8)
    cv2.putText(canvas, "COMPUTER VISION", (40, 85), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (15, 23, 42), 3, cv2.LINE_AA)
    cv2.putText(canvas, "WORKSHOP 2026 - OCR LAB", (40, 155), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (15, 23, 42), 2, cv2.LINE_AA)
    cv2.imwrite(path, canvas)


def main():
    img_path = "ocr_sample.png"
    if not os.path.exists(img_path):
        create_sample_text_image(img_path)
        print(f"Created sample OCR image: {img_path}")

    img = cv2.imread(img_path)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {img_path}")

    # Preprocessing pipeline to boost OCR accuracy (~60% -> 90%+)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # Extract text using --psm 6 (Uniform block of text)
    # Use lang="tha+eng" if Thai traineddata is installed
    config = "--psm 6"
    extracted = pytesseract.image_to_string(thresh, lang="eng", config=config).strip()

    print("=== Extracted OCR Text ===")
    print(extracted)
    print("==========================")

    cv2.imshow("Original", img)
    cv2.imshow("Preprocessed (Otsu Binary)", thresh)
    print("Press any key on an image window to close.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
