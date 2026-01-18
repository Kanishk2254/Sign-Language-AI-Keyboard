import cv2
import mediapipe as mp
import pickle
import numpy as np
import pyttsx3
import time

# Configuration
STABILITY_THRESHOLD = 2.0  # Seconds to hold gesture

# Load Model
with open('model.p', 'rb') as f:
    model = pickle.load(f)['model']

# Init MediaPipe & TTS
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=0.8)
engine = pyttsx3.init()

cap = cv2.VideoCapture(0)

sentence = ""
last_prediction = None
start_time = None
action_performed = False  # Lock to prevent multi-typing

while True:
    ret, frame = cap.read()
    if not ret: break
    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    current_prediction = None

    if results.multi_hand_landmarks:
        hand_landmarks = results.multi_hand_landmarks[0]
        mp.solutions.drawing_utils.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
        
        # Preprocessing
        wrist = hand_landmarks.landmark[0]
        coords = []
        for lm in hand_landmarks.landmark:
            coords.extend([lm.x - wrist.x, lm.y - wrist.y, lm.z - wrist.z])
        
        # Prediction
        current_prediction = model.predict([np.asarray(coords)])[0]

        # Stability Logic
        if current_prediction == last_prediction:
            if start_time is None:
                start_time = time.time()
            
            elapsed = time.time() - start_time
            
            # Perform action only once after threshold
            if elapsed >= STABILITY_THRESHOLD and not action_performed:
                if current_prediction == "SPACE":
                    sentence += " "
                elif current_prediction == "DEL":
                    sentence = sentence[:-1]
                else:
                    sentence += current_prediction
                
                action_performed = True # Lock until gesture changes
                print(f"Updated Sentence: {sentence}")
        else:
            # Gesture changed, reset timer and lock
            last_prediction = current_prediction
            start_time = time.time()
            action_performed = False

        # Display progress bar for stability
        if start_time and not action_performed:
            progress = int(((time.time() - start_time) / STABILITY_THRESHOLD) * 200)
            cv2.rectangle(frame, (10, 80), (10 + progress, 90), (0, 255, 0), -1)

    else:
        # No hand detected, reset stability
        last_prediction = None
        start_time = None
        action_performed = False

    # UI Feedback
    cv2.putText(frame, f"Gesture: {current_prediction if current_prediction else 'None'}", 
                (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
    
    # Sentence Display Bar
    cv2.rectangle(frame, (0, h-60), (w, h), (0, 0, 0), -1)
    cv2.putText(frame, f"Sentence: {sentence}", (15, h-20), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("Sign Language Keyboard", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord(' '): # TTS Speak
        engine.say(sentence)
        engine.runAndWait()
    elif key == ord('c'): # Manual Clear
        sentence = ""

cap.release()
cv2.destroyAllWindows()