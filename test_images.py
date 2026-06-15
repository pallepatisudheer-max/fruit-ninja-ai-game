import cv2

images = [
    "assets/fruits/apple.jpg",
    "assets/fruits/banana.jpg",
    "assets/fruits/bomb.jpg",
    "assets/fruits/orange.jpeg",
    "assets/fruits/watermelon.jpg"
]

for path in images:

    img = cv2.imread(path)

    if img is None:
        print(f"FAILED: {path}")
    else:
        print(f"SUCCESS: {path}")