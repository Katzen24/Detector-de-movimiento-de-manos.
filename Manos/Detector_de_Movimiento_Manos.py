import cv2
import mediapipe as mp

cap = cv2.VideoCapture(1)

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

with mp_hands.Hands(
    model_complexity=0,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
) as manos:
    while cap.isOpened():
        ret, frame = cap.read()

        if not ret:
            break

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        resultado = manos.process(frame_rgb)

        if resultado.multi_hand_landmarks:
            for mano in resultado.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    frame,
                    mano,
                    mp_hands.HAND_CONNECTIONS
                )

        cv2.imshow('Manos', frame)

        if cv2.waitKey(5) & 0xFF == 27:
            break

cap.release()
cv2.destroyAllWindows()