"""
Session 4 - Project B (Option A): Face Recognition Attendance System (face_recognition / dlib).
Place reference photos inside 'known_faces/<PersonName>.jpg' before running.
"""
import csv
from datetime import datetime
import os
import time
import cv2
import numpy as np

try:
    import face_recognition
except ImportError as exc:
    raise ImportError(
        "Missing 'face_recognition'. Install via 'pip install face_recognition' "
        "or run 'main_lbph.py' (OpenCV LBPH option) instead."
    ) from exc

KNOWN_DIR = "known_faces"
OUTPUT_CSV = os.path.join("output", "attendance.csv")
TOLERANCE = 0.45
PROCESS_EVERY_N_FRAMES = 3


def load_known_faces(folder: str):
    encodings, names = [], []
    os.makedirs(folder, exist_ok=True)
    for fname in sorted(os.listdir(folder)):
        if not fname.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        path = os.path.join(folder, fname)
        img = face_recognition.load_image_file(path)
        encs = face_recognition.face_encodings(img)
        if encs:
            encodings.append(encs[0])
            names.append(os.path.splitext(fname)[0])
            print(f"Loaded reference face: {names[-1]}")
    return encodings, names


def log_attendance(name: str, logged_today: set) -> None:
    if name == "Unknown" or name in logged_today:
        return
    os.makedirs("output", exist_ok=True)
    file_exists = os.path.exists(OUTPUT_CSV)
    now = datetime.now()
    with open(OUTPUT_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Name", "Date", "Time"])
        writer.writerow([name, now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S")])
    logged_today.add(name)
    print(f"[Attendance Logged] {name} at {now.strftime('%H:%M:%S')}")


def main():
    known_encodings, known_names = load_known_faces(KNOWN_DIR)
    if not known_encodings:
        print(f"Warning: No face images found in '{KNOWN_DIR}/'. Add <Name>.jpg files to recognize people.")

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    if not cap.isOpened():
        raise RuntimeError("Error: Could not open webcam.")

    logged_today = set()
    frame_idx = 0
    face_locations = []
    face_names = []
    prev_time = time.time()

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            frame_idx += 1

            # Process 0.25x scaled frame every N frames to maintain >= 15 FPS
            if frame_idx % PROCESS_EVERY_N_FRAMES == 0 and known_encodings:
                small = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
                rgb_small = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
                face_locations = face_recognition.face_locations(rgb_small)
                face_encodings = face_recognition.face_encodings(rgb_small, face_locations)

                face_names = []
                for enc in face_encodings:
                    dists = face_recognition.face_distance(known_encodings, enc)
                    best_idx = int(np.argmin(dists))
                    if dists[best_idx] <= TOLERANCE:
                        name = known_names[best_idx]
                        log_attendance(name, logged_today)
                    else:
                        name = "Unknown"
                    face_names.append(name)

            for (top, right, bottom, left), name in zip(face_locations, face_names):
                top, right, bottom, left = top * 4, right * 4, bottom * 4, left * 4
                color = (0, 200, 0) if name != "Unknown" else (0, 0, 255)
                cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
                cv2.putText(frame, name, (left, max(top - 8, 20)), cv2.FONT_HERSHEY_SIMPLEX, 0.75, color, 2, cv2.LINE_AA)

            curr_time = time.time()
            fps = 1.0 / max(curr_time - prev_time, 1e-6)
            prev_time = curr_time
            cv2.putText(frame, f"FPS: {int(fps)}", (15, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2, cv2.LINE_AA)

            cv2.imshow("Project B (dlib) - Face Attendance", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
