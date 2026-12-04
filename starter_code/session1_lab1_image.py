"""
Session 1 - Lab 1: Image Loading, NumPy Shape, ROI Slicing, and Grayscale Conversion.
Creates a synthetic sample image if 'sample.jpg' is not present so this script runs out of the box.
"""
import os
import cv2
import numpy as np


def create_sample_image(path: str) -> None:
    """Generate a synthetic 400x600 BGR test image if no sample image exists."""
    canvas = np.full((400, 600, 3), (245, 248, 252), dtype=np.uint8)
    cv2.rectangle(canvas, (100, 50), (400, 300), (199, 132, 2), -1)  # Accent blue box in BGR
    cv2.circle(canvas, (250, 175), 70, (255, 255, 255), -1)
    cv2.putText(
        canvas,
        "CV WORKSHOP",
        (135, 355),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.1,
        (30, 41, 59),
        2,
        cv2.LINE_AA,
    )
    cv2.imwrite(path, canvas)


def main():
    img_path = "sample.jpg"
    if not os.path.exists(img_path):
        create_sample_image(img_path)
        print(f"Generated synthetic sample image: {img_path}")

    img = cv2.imread(img_path)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {img_path}")

    # 1. Inspect NumPy array metadata (Height, Width, Channels)
    h, w, c = img.shape
    print(f"Image Shape : ({h}, {w}, {c}) -> Height={h}, Width={w}, Channels={c}")
    print(f"Data Type   : {img.dtype}")
    print(f"Center BGR  : {img[h // 2, w // 2]}")

    # 2. Array Slicing -> Region of Interest (ROI): img[y1:y2, x1:x2]
    roi = img[50:300, 100:400]

    # 3. Color Space Conversion: BGR -> Grayscale (saves 66% memory)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 4. Resize (Note: cv2.resize uses (Width, Height) order)
    resized = cv2.resize(img, (300, 200))

    # 5. Save output files
    cv2.imwrite("output_roi.jpg", roi)
    cv2.imwrite("output_gray.jpg", gray)
    cv2.imwrite("output_resized.jpg", resized)
    print("Saved output_roi.jpg, output_gray.jpg, and output_resized.jpg")

    cv2.imshow("Original (BGR)", img)
    cv2.imshow("ROI [50:300, 100:400]", roi)
    cv2.imshow("Grayscale", gray)
    print("Press any key on an image window to close.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
