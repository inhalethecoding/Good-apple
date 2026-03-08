import cv2
import os
import time
import pygame

ASCII_CHARS = "@%#*+=-:. "

SCALE = 0.15   # smaller so it fits terminal

# start audio
pygame.mixer.init()
pygame.mixer.music.load("badapple.mp3")
pygame.mixer.music.play()

cap = cv2.VideoCapture("badapple.mp4")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    h, w = gray.shape
    new_w = int(w * SCALE)
    new_h = int(h * SCALE * 0.5)

    gray = cv2.resize(gray, (new_w, new_h))

    ascii_frame = ""

    for row in gray:
        for pixel in row:
            index = int(pixel) * (len(ASCII_CHARS) - 1) // 255
            ascii_frame += ASCII_CHARS[index]
        ascii_frame += "\n"

    os.system("cls")
    print(ascii_frame)

    time.sleep(1/53)

cap.release()
