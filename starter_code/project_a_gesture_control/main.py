"""
Session 4 - Project A: Hand Skeleton Gesture Control
Uses MediaPipe Hands (21 landmarks), 5-frame temporal smoothing (SMOOTH = 5),
1.0s cooldown (COOLDOWN = 1.0), and PyAutoGUI automation with FAILSAFE enabled.
"""
from collections import deque
import time
import cv2
import mediapipe as mp
import pyautogui

pyautogui.FAILSAFE = True

SMOOTH = 5
COOLDOWN = 1.0
TIP_IDS = [4, 8, 12, 16, 20]
PIP_IDS = [3, 6, 10, 14, 18]


def count_fingers(hand_landmarks, handedness_label: str) -> int:
    """Count extended fingers using MediaPipe landmark coordinates."""
    lms = hand_landmarks.landmark
    fingers = []

    # Thumb check (depends on Left vs Right hand in mirrored frame)
    if handedness_label == "Right":
        fingers.append(1 if lms[TIP_IDS[0]].x < lms[PIP_IDS[0]].x else 0)
    else:
        fingers.append(1 if lms[TIP_IDS[0]].x > lms[PIP_IDS[0]].x else 0)

    # Index, Middle, Ring, Pinky: tip.y < pip.y means finger is up
    for i in range(1, 5):
        fingers.append(1 if lms[TIP_IDS[i]].y < lms[PIP_IDS[i]].y else 0)

    return sum(fingers)


def trigger_action(finger_count: int) -> str:
    """Map stable finger count to PyAutoGUI keyboard actions."""
    if finger_count == 1:
        pyautogui.press("right")
        return "Next Slide (Right Arrow)"
    if finger_count == 2:
        pyautogui.press("left")
        return "Previous Slide (Left Arrow)"
    if finger_count == 5:
        pyautogui.press("space")
        return "Play / Pause (Space)"
    if finger_count == 0:
        return "Idle / Fist"
    return f"{finger_count} Fingers (No Action)"


def main():
    mp_hands = mp.solutions.hands
    mp_draw = mp.solutions.drawing_utils
    hands = mp_hands.Hands(
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.6,
    )

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    if not cap.isOpened():
        raise RuntimeError("Error: Could not open webcam.")

    history = deque(maxlen=SMOOTH)
    last_trigger_time = 0.0
    last_action_text = "Waiting for gesture..."
    prev_time = time.time()

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = hands.process(rgb)

            current_count = None
            if results.multi_hand_landmarks and results.multi_handedness:
                hand_lms = results.multi_hand_landmarks[0]
                label = results.multi_handedness[0].classification[0].label
                mp_draw.draw_landmarks(frame, hand_lms, mp_hands.HAND_CONNECTIONS)

                current_count = count_fingers(hand_lms, label)
                history.append(current_count)

                now = time.time()
                if (
                    len(history) == SMOOTH
                    and len(set(history)) == 1
                    and current_count in (1, 2, 5)
                    and (now - last_trigger_time >= COOLDOWN)
                ):
                    last_action_text = trigger_action(current_count)
                    last_trigger_time = now
                    print(f"[Action] {last_action_text}")
            else:
                history.clear()

            curr_time = time.time()
            fps = 1.0 / max(curr_time - prev_time, 1e-6)
            prev_time = curr_time

            cv2.putText(frame, f"FPS: {int(fps)}", (15, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2, cv2.LINE_AA)
            cv2.putText(frame, f"Fingers: {current_count}", (15, 62), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (233, 165, 14), 2, cv2.LINE_AA)
            cv2.putText(frame, f"Action: {last_action_text}", (15, 94), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA)

            cv2.imshow("Project A - Hand Gesture Control (Press 'q' to quit)", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        hands.close()
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
