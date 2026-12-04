"""
Session 1 - Lab 2: Live Webcam Stream with Safe try-finally Cleanup.
Press 's' to save a snapshot, press 'q' to quit.
"""
from datetime import datetime
import cv2


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Error: Could not open webcam.")

    print("Webcam started. Press 's' to save a snapshot or 'q' to quit.")
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Warning: Failed to read frame from webcam.")
                break

            frame = cv2.flip(frame, 1)
            cv2.putText(
                frame,
                "Press 's' to save | 'q' to quit",
                (15, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2,
                cv2.LINE_AA,
            )
            cv2.imshow("Session 1 - Webcam Stream", frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord("s"):
                filename = f"snapshot_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.jpg"
                cv2.imwrite(filename, frame)
                print(f"Saved snapshot: {filename}")
            elif key == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
        print("Webcam released cleanly.")


if __name__ == "__main__":
    main()
