"""
Computer Vision Workshop Series - Standard Camera Boilerplate
Session 4: 640x480 webcam capture with mirror flip, FPS counter, and safe cleanup.
"""
import time
import cv2


def main():
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    if not cap.isOpened():
        raise RuntimeError("Error: Could not open webcam (index 0).")

    prev_time = time.time()

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Warning: Failed to grab frame.")
                break

            # Mirror flip for natural webcam interaction
            frame = cv2.flip(frame, 1)

            # Calculate real-time FPS
            curr_time = time.time()
            fps = 1.0 / max(curr_time - prev_time, 1e-6)
            prev_time = curr_time

            # Overlay FPS badge
            cv2.putText(
                frame,
                f"FPS: {int(fps)}",
                (15, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2,
                cv2.LINE_AA,
            )

            cv2.imshow("CV Workshop - Boilerplate (Press 'q' to quit)", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
        print("Camera released safely.")


if __name__ == "__main__":
    main()
