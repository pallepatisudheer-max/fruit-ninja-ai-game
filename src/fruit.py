import cv2
import random
import numpy as np


class Fruit:
    def __init__(self, width, height):

        self.radius = 60

        self.x = random.randint(self.radius, width - self.radius)
        self.y = height + self.radius

        self.vx = random.randint(-4, 4)
        self.vy = random.randint(-22, -18)

        self.gravity = 0.5

        fruit_paths = [
            "assets/fruits/apple.png",
            "assets/fruits/banana.png",
            "assets/fruits/orange.png",
            "assets/fruits/watermelon.png"
        ]

        image_path = random.choice(fruit_paths)

        self.image = cv2.imread(
            image_path,
            cv2.IMREAD_UNCHANGED
        )
        print("Loaded fruit:", image_path)
        print(self.image is not None)
        self.image = cv2.resize(
            self.image,
            (120, 120)
        )

    def update(self):

        self.x += self.vx
        self.y += self.vy

        self.vy += self.gravity

    def draw(self, frame):

        h, w = self.image.shape[:2]

        x1 = int(self.x - w // 2)
        y1 = int(self.y - h // 2)

        x2 = x1 + w
        y2 = y1 + h

        if (
            x1 < 0 or
            y1 < 0 or
            x2 > frame.shape[1] or
            y2 > frame.shape[0]
        ):
            return

        roi = frame[y1:y2, x1:x2]

        if self.image.shape[2] == 4:

            alpha = self.image[:, :, 3] / 255.0

            for c in range(3):
                roi[:, :, c] = (
                    (1 - alpha) * roi[:, :, c]
                    + alpha * self.image[:, :, c]
                )

        else:
            roi[:] = self.image[:, :, :3]

    def check_collision(self, point):

        if point is None:
            return False

        x, y = point

        distance = (
            (self.x - x) ** 2 +
            (self.y - y) ** 2
        ) ** 0.5

        return distance < self.radius +25