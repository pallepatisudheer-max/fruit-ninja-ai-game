import cv2
from src.hand_tracker import HandTracker
from src.effects import BladeEffect, SliceEffect
from src.fruit import Fruit
from src.bomb import Bomb
from src.score_manager import ScoreManager

cap = cv2.VideoCapture(0)

width = 1280
height = 720

tracker = HandTracker()
blade = BladeEffect()
slice_effect = SliceEffect()

fruits = []
bombs = []

spawn_counter = 0
score = 0
lives = 3
game_over = False

score_manager = ScoreManager()
high_score = score_manager.get_high_score()

# ---------------- START SCREEN ---------------- #

start_screen = True

while start_screen:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (width, height))

    cv2.putText(
        frame,
        "FRUIT NINJA AI",
        (280, 250),
        cv2.FONT_HERSHEY_SIMPLEX,
        2,
        (0, 255, 255),
        4
    )

    cv2.putText(
        frame,
        "Press S To Start",
        (400, 350),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        3
    )

    cv2.imshow("Fruit Ninja Game", frame)

    key = cv2.waitKey(1)

    if key == ord("s"):
        start_screen = False

    elif key == 27:
        cap.release()
        cv2.destroyAllWindows()
        exit()

# ---------------- MAIN GAME LOOP ---------------- #

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (width, height))

    # GAME OVER SCREEN
    if game_over:

        cv2.putText(
            frame,
            "GAME OVER",
            (350, 300),
            cv2.FONT_HERSHEY_SIMPLEX,
            2,
            (0, 0, 255),
            5
        )

        cv2.putText(
            frame,
            f"Final Score: {score}",
            (420, 380),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 255),
            3
        )

        cv2.putText(
            frame,
            "Press R To Restart",
            (380, 450),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        cv2.imshow("Fruit Ninja Game", frame)

        key = cv2.waitKey(1)

        if key == ord("r"):
            score = 0
            lives = 3
            fruits.clear()
            bombs.clear()
            game_over = False

        elif key == 27:
            break

        continue

    # HAND TRACKING

    tracker.find_hands(frame, draw=False)

    finger_pos = tracker.get_index_finger_position(frame)

    blade.update(finger_pos)
    blade.draw(frame)

    # SPAWN FRUITS

    spawn_counter += 1

    if spawn_counter >= 25:
        fruits.append(Fruit(width, height))
        spawn_counter = 0

    # SPAWN BOMB

    if len(bombs) < 1:
        bombs.append(Bomb(width, height))

    # FRUIT LOGIC

    for fruit in fruits[:]:

        fruit.update()

        if fruit.check_collision(finger_pos):

            slice_effect.add(fruit.x, fruit.y)

            score += 1

            if score > high_score:
                high_score = score
                score_manager.save_high_score(high_score)

            fruits.remove(fruit)
            continue

        fruit.draw(frame)

        if fruit.y > height + 100:

            if fruit in fruits:
                fruits.remove(fruit)

    # BOMB LOGIC

    for bomb in bombs[:]:

        bomb.update()
        bomb.draw(frame)

        if bomb.check_collision(finger_pos):

            lives -= 1

            bombs.remove(bomb)

            if lives <= 0:
                game_over = True

            continue

        if bomb.y > height + 100:

            if bomb in bombs:
                bombs.remove(bomb)

    # EFFECTS

    slice_effect.draw(frame)

    # POINTER

    if finger_pos:
        cv2.circle(frame, finger_pos, 15, (0, 255, 0), -1)

    # UI

    cv2.putText(
        frame,
        f"Score: {score}",
        (30, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.2,
        (255, 255, 255),
        3
    )

    cv2.putText(
        frame,
        f"Lives: {lives}",
        (30, 110),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.2,
        (0, 0, 255),
        3
    )

    cv2.putText(
        frame,
        f"High Score: {high_score}",
        (30, 160),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    cv2.imshow("Fruit Ninja Game", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

