import cv2
from src.fruit import Fruit

cap = cv2.VideoCapture(0)

width = 1280
height = 720

fruits = []

spawn_counter = 0

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    frame = cv2.resize(frame, (width, height))

    spawn_counter += 1

    if spawn_counter > 25:
        fruits.append(Fruit(width, height))
        spawn_counter = 0

    for fruit in fruits[:]:

        fruit.update()
        fruit.draw(frame)

        if fruit.y > height + 100:
            fruits.remove(fruit)

    cv2.imshow("Fruit Test", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()