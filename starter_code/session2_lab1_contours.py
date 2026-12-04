"""
Session 2 - Lab 1: Drawing Primitives, GaussianBlur, Canny Edge Detection,
findContours, and boundingRect object counting.
"""
import cv2
import numpy as np

MIN_AREA = 500


def create_test_shapes() -> np.ndarray:
    """Create a synthetic image with geometric shapes for contour detection."""
    img = np.full((420, 640, 3), 255, dtype=np.uint8)
    cv2.rectangle(img, (50, 60), (190, 200), (199, 132, 2), -1)
    cv2.circle(img, (320, 140), 70, (22, 163, 74), -1)
    pts = np.array([[470, 220], [540, 70], [600, 220]], np.int32)
    cv2.fillPoly(img, [pts], (220, 38, 38))
    cv2.rectangle(img, (120, 270), (500, 360), (71, 85, 105), -1)
    # Small noise speck that should be filtered out by MIN_AREA
    cv2.circle(img, (40, 380), 4, (0, 0, 0), -1)
    return img


def main():
    img = create_test_shapes()
    output = img.copy()

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)

    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    count = 0
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < MIN_AREA:
            continue
        count += 1
        x, y, w, h = cv2.boundingRect(cnt)
        cv2.rectangle(output, (x, y), (x + w, y + h), (0, 180, 0), 2)
        cv2.putText(
            output,
            f"Obj #{count} ({int(area)} px)",
            (x, max(y - 8, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 140, 0),
            2,
            cv2.LINE_AA,
        )

    cv2.putText(
        output,
        f"Total Detected Objects: {count}",
        (15, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (199, 132, 2),
        2,
        cv2.LINE_AA,
    )

    cv2.imshow("Canny Edges", edges)
    cv2.imshow("Detected Contours & Bounding Boxes", output)
    print(f"Detected {count} objects with area >= {MIN_AREA} px. Press any key to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
