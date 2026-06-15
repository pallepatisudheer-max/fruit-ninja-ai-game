import cv2
from src.hand_tracker import HandTracker
from src.effects import BladeEffect

cap = cv2.VideoCapture(0)

tracker = HandTracker()
blade = BladeEffect()

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    tracker.find_hands(frame)

    finger_pos = tracker.get_index_finger_position(frame)

    blade.update(finger_pos)
    blade.draw(frame)

    if finger_pos:
        cv2.circle(frame, finger_pos, 15, (0, 255, 0), -1)

    cv2.imshow("Fruit Ninja Prototype", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()