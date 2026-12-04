"""
Session 3 - Lab 2: MediaPipe Hands 21 Landmarks, Normalized-to-Pixel Conversion,
Euclidean Distance Pinch Detection (< 40 px), and Evidence Saving.
"""
import math
import os
import time
from datetime import datetime
import cv2
import mediapipe as mp

PINCH_THRESHOLD_PX = 40
SAVE_COOLDOWN_SEC = 2.0


def main():
    os.makedirs("output", exist_ok=True)
    mp_hands = mp.solutions.hands
    mp_draw = mp.solutions.drawing_utils

    hands = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.6,
    )

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    if not cap.isOpened():
        raise RuntimeError("Error: Could not open webcam.")

    last_save = 0.0

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            h, w, _ = frame.shape

            # Golden Rule: Convert BGR (OpenCV) -> RGB (MediaPipe)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = hands.process(rgb)

            if results.multi_hand_landmarks:
                for hand_lms in results.multi_hand_landmarks:
                    mp_draw.draw_landmarks(frame, hand_lms, mp_hands.HAND_CONNECTIONS)

                    # Landmark 4 = Thumb Tip, Landmark 8 = Index Finger Tip
                    lm4 = hand_lms.landmark[4]
                    lm8 = hand_lms.landmark[8]
                    x4, y4 = int(lm4.x * w), int(lm4.y * h)
                    x8, y8 = int(lm8.x * w), int(lm8.y * h)

                    dist = math.hypot(x8 - x4, y8 - y4)
                    is_pinch = dist < PINCH_THRESHOLD_PX
                    color = (0, 200, 0) if is_pinch else (233, 165, 14)

                    cv2.circle(frame, (x4, y4), 8, color, -1)
                    cv2.circle(frame, (x8, y8), 8, color, -1)
                    cv2.line(frame, (x4, y4), (x8, y8), color, 2, cv2.LINE_AA)

                    label = f"Dist: {dist:.1f} px | {'PINCH!' if is_pinch else 'OPEN'}"
                    cv2.putText(frame, label, (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2, cv2.LINE_AA)

                    now = time.time()
                    if is_pinch and (now - last_save > SAVE_COOLDOWN_SEC):
                        fname = os.path.join(
                            "output", f"pinch_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.jpg"
                        )
                        cv2.imwrite(fname, frame)
                        print(f"Pinch detected! Evidence saved: {fname}")
                        last_save = now

            cv2.imshow("Session 3 - MediaPipe Hand Pinch", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        hands.close()
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
