# backend/gesture_detection/capture.py

import cv2
import os
import csv
import time
import mediapipe as mp

# -------- Settings --------
gesture_name = "you"          # change per gesture
num_samples = 30                   # samples per gesture
save_dir = "../dataset"
os.makedirs(save_dir, exist_ok=True)

csv_path = os.path.join(save_dir, "gestures.csv")

# -------- MediaPipe Setup --------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# -------- Webcam --------
cap = cv2.VideoCapture(0)
count = 0

num_landmarks = 21  # per hand

# -------- CSV Header --------
if not os.path.exists(csv_path):
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        header = ["hand_count"]
        # Hand 1 landmarks
        for i in range(num_landmarks):
            header += [f"hand1_x{i}", f"hand1_y{i}", f"hand1_z{i}"]
        # Hand 2 landmarks
        for i in range(num_landmarks):
            header += [f"hand2_x{i}", f"hand2_y{i}", f"hand2_z{i}"]
        header.append("label")
        writer.writerow(header)

# timer for auto-capture
last_save_time = time.time()
save_interval = 1.0  # seconds

# -------- Capture Loop --------
while True:
    ret, frame = cap.read()
    if not ret:
        continue

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)

    # Initialize landmarks for 2 hands
    landmarks = [0.0] * (num_landmarks * 3 * 2)
    hand_count = 0

    if results.multi_hand_landmarks:
        hand_count = len(results.multi_hand_landmarks)

        for idx, hand in enumerate(results.multi_hand_landmarks):
            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

            # Handedness detection
            handedness = "Right"
            if results.multi_handedness and idx < len(results.multi_handedness):
                handedness = results.multi_handedness[idx].classification[0].label

            # Wrist-centered normalization
            wrist = hand.landmark[0]
            wx, wy, wz = wrist.x, wrist.y, wrist.z

            # Put landmarks in correct segment: hand1 -> first 63, hand2 -> next 63
            start = idx * num_landmarks * 3
            for lm_idx, lm in enumerate(hand.landmark):
                x, y, z = lm.x - wx, lm.y - wy, lm.z - wz
                if handedness == "Left":
                    x = -x
                landmarks[start + lm_idx*3:start + lm_idx*3 + 3] = [x, y, z]

    # Info text
    cv2.putText(frame, f"Captured: {count}/{num_samples}", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
    cv2.putText(frame, "Auto-saving every 1s. Press Q to quit.",
                (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("Hybrid Gesture Capture", frame)
    key = cv2.waitKey(1) & 0xFF

    # -------- Auto Save Sample every 1 second --------
    now = time.time()
    if now - last_save_time >= save_interval and count < num_samples:
        # Only save if landmarks vector is correct length
        if len(landmarks) == num_landmarks * 3 * 2 and hand_count > 0:
            with open(csv_path, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([hand_count] + landmarks + [gesture_name])
            count += 1
            last_save_time = now
            print(f"Saved sample {count}/{num_samples}")
        else:
            # skip if no hand detected
            last_save_time = now

    if key == ord('q') or count >= num_samples:
        break

cap.release()
cv2.destroyAllWindows()
