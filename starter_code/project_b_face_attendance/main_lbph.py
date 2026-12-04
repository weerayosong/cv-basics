"""
Session 4 - Project B (Option B): Face Recognition Attendance System (OpenCV LBPH).
Requires 'opencv-contrib-python'. Place grayscale/color face images inside 'known_faces/<PersonName>/*.jpg'.
"""
import csv
from datetime import datetime
import os
import time
import cv2
import numpy as np

KNOWN_DIR = "known_faces"
MODEL_PATH = os.path.join("output", "lbph_model.yml")
OUTPUT_CSV = os.path.join("output", "attendance.csv")
FACE_SIZE = (200, 200)
CONFIDENCE_THRESH = 70.0


def train_lbph_model(known_dir: str, face_cascade):
    faces, labels = [], []
    label_map = {}
    os.makedirs(known_dir, exist_ok=True)

    current_id = 0
    for person_name in sorted(os.listdir(known_dir)):
        person_path = os.path.join(known_dir, person_name)
        if not os.path.isdir(person_path):
            continue
        label_map[current_id] = person_name
        for fname in sorted(os.listdir(person_path)):
            if not fname.lower().endswith((".jpg", ".jpeg", ".png")):
                continue
            img = cv2.imread(os.path.join(person_path, fname), cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue
            detected = face_cascade.detectMultiScale(img, 1.1, 5)
            if len(detected) > 0:
                x, y, w, h = detected[0]
                roi = cv2.resize(img[y : y + h, x : x + w], FACE_SIZE)
            else:
                roi = cv2.resize(img, FACE_SIZE)
            faces.append(roi)
            labels.append(current_id)
        current_id += 1

    if not faces:
        return None, {}

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(labels))
    os.makedirs("output", exist_ok=True)
    recognizer.save(MODEL_PATH)
    print(f"Trained LBPH model on {len(faces)} images and saved to {MODEL_PATH}")
    return recognizer, label_map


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
    if not hasattr(cv2, "face"):
        raise RuntimeError(
            "cv2.face is unavailable. Install 'opencv-contrib-python' to use LBPH."
        )

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    recognizer, label_map = train_lbph_model(KNOWN_DIR, face_cascade)
    if recognizer is None:
        print(f"Warning: No training folders found in '{KNOWN_DIR}/<PersonName>/'.")

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    if not cap.isOpened():
        raise RuntimeError("Error: Could not open webcam.")

    logged_today = set()
    prev_time = time.time()

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(60, 60))

            for (x, y, w, h) in faces:
                name = "Unknown"
                if recognizer is not None:
                    roi = cv2.resize(gray[y : y + h, x : x + w], FACE_SIZE)
                    label_id, confidence = recognizer.predict(roi)
                    if confidence < CONFIDENCE_THRESH:
                        name = label_map.get(label_id, "Unknown")
                        log_attendance(name, logged_today)

                color = (0, 200, 0) if name != "Unknown" else (0, 0, 255)
                cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
                cv2.putText(frame, name, (x, max(y - 8, 20)), cv2.FONT_HERSHEY_SIMPLEX, 0.75, color, 2, cv2.LINE_AA)

            curr_time = time.time()
            fps = 1.0 / max(curr_time - prev_time, 1e-6)
            prev_time = curr_time
            cv2.putText(frame, f"FPS: {int(fps)}", (15, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2, cv2.LINE_AA)

            cv2.imshow("Project B (LBPH) - Face Attendance", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
