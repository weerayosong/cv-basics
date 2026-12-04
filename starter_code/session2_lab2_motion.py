"""
Session 2 - Lab 2: Motion Detection via Frame Differencing (cv2.absdiff + dilate + findContours).
Press 'q' to quit.
"""
import cv2

MIN_MOTION_AREA = 1000
DIFF_THRESHOLD = 25


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Error: Could not open webcam.")

    ret, prev_frame = cap.read()
    if not ret:
        cap.release()
        raise RuntimeError("Error: Could not read initial frame.")

    prev_gray = cv2.cvtColor(cv2.flip(prev_frame, 1), cv2.COLOR_BGR2GRAY)
    prev_gray = cv2.GaussianBlur(prev_gray, (21, 21), 0)

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (21, 21), 0)

            diff = cv2.absdiff(prev_gray, gray)
            _, thresh = cv2.threshold(diff, DIFF_THRESHOLD, 255, cv2.THRESH_BINARY)
            dilated = cv2.dilate(thresh, None, iterations=2)

            contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

            motion_detected = False
            for cnt in contours:
                if cv2.contourArea(cnt) < MIN_MOTION_AREA:
                    continue
                motion_detected = True
                x, y, w, h = cv2.boundingRect(cnt)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

            status = "STATUS: MOTION DETECTED" if motion_detected else "STATUS: STATIC"
            color = (0, 0, 255) if motion_detected else (0, 200, 0)
            cv2.putText(frame, status, (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.85, color, 2, cv2.LINE_AA)

            cv2.imshow("Session 2 - Motion Detection", frame)
            cv2.imshow("Motion Mask (Threshold + Dilate)", dilated)

            prev_gray = gray
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
