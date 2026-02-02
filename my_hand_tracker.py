import sys
import os

# 1. FORCE THE PATH (This tells Python exactly where your libraries are)
lib_path = r'C:\Users\USER\AppData\Local\Python\pythoncore-3.12-64\Lib\site-packages'
if lib_path not in sys.path:
    sys.path.append(lib_path)

import cv2
import serial
import time

# Now try the import after forcing the path
try:
    import mediapipe as mp
    mp_hands = mp.solutions.hands
    mp_draw = mp.solutions.drawing_utils
    print("MediaPipe successfully loaded from forced path!")
except Exception as e:
    print(f"Still failing to find MediaPipe. Error: {e}")
    print("Current search paths:", sys.path)
    sys.exit()

# 2. Setup Serial
port = 'COM6' 
try:
    ser = serial.Serial(port, 9600, timeout=1)
    time.sleep(2)
    print("Connected to Arduino!")
except:
    print(f"Close Serial Monitor on {port}!")
    sys.exit()

# 3. Initialize Hands
hands_engine = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, img = cap.read()
    if not success: continue

    img = cv2.flip(img, 1)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands_engine.process(img_rgb)

    finger_count = 0
    if results.multi_hand_landmarks:
        for hand_lms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, hand_lms, mp_hands.HAND_CONNECTIONS)
            
            # Tips: Index(8), Middle(12), Ring(16), Pinky(20)
            tips = [8, 12, 16, 20]
            for tip in tips:
                if hand_lms.landmark[tip].y < hand_lms.landmark[tip - 2].y:
                    finger_count += 1
            
            # Thumb (Logic check based on X-axis)
            if hand_lms.landmark[4].x < hand_lms.landmark[3].x:
                finger_count += 1

    ser.write(str(finger_count).encode())
    cv2.putText(img, f'Fingers: {finger_count}', (50, 100), 
                cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)
    cv2.imshow("Hand Control", img)

    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()
ser.close()