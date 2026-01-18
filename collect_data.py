import cv2
import mediapipe as mp
import pickle
import numpy as np
import os

# Initialize MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Load existing data or initialize new
DATA_FILE = 'data.p'
if os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'rb') as f:
        dataset = pickle.load(f)
    data = dataset['data']
    labels = dataset['labels']
    print(f"Loaded existing data. Current samples: {len(data)}")
else:
    data = []
    labels = []
    print("Starting new dataset.")

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret: break
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    current_coords = None
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Normalize landmarks relative to wrist (landmark 0)
            wrist = hand_landmarks.landmark[0]
            current_coords = []
            for lm in hand_landmarks.landmark:
                current_coords.extend([lm.x - wrist.x, lm.y - wrist.y, lm.z - wrist.z])

    cv2.putText(frame, "A-Z: Save Letter | 1: SPACE | 2: DEL | Q: Quit", (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    cv2.imshow("Data Collector", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    
    # Logic for mapping keys
    label_to_save = None
    if ord('a') <= key <= ord('z'):
        label_to_save = chr(key).upper()
    elif key == ord('1'):
        label_to_save = "SPACE"
    elif key == ord('2'):
        label_to_save = "DEL"

    if label_to_save and current_coords:
        data.append(current_coords)
        labels.append(label_to_save)
        print(f"Saved: {label_to_save} | Total Samples: {len(data)}")

# Save updated dataset
with open(DATA_FILE, 'wb') as f:
    pickle.dump({'data': data, 'labels': labels}, f)

cap.release()
cv2.destroyAllWindows()