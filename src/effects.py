
import cv2


class BladeEffect:

    def __init__(self):
        self.points = []

    def update(self, point):

        if point:
            self.points.append(point)

        if len(self.points) > 15:
            self.points.pop(0)

    def draw(self, frame):

        for i in range(1, len(self.points)):

            cv2.line(
                frame,
                self.points[i - 1],
                self.points[i],
                (0, 255, 255),
                5
            )


class SliceEffect:

    def __init__(self):
        self.effects = []

    def add(self, x, y):

        self.effects.append(
            [x, y, 20]
        )

    def draw(self, frame):

        for effect in self.effects[:]:

            x, y, radius = effect

            cv2.circle(
                frame,
                (int(x), int(y)),
                radius,
                (0, 255, 255),
                3
            )

            effect[2] += 5

            if effect[2] > 60:
                self.effects.remove(effect)

