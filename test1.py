import threading
import pygame
import cv2
import imutils
import time

cap = cv2.VideoCapture(2, cv2.CAP_DSHOW)

_, start_frame = cap.read()
start_frame = imutils.resize(start_frame, width=500)
start_frame = cv2.cvtColor(start_frame, cv2.COLOR_BGR2GRAY)
start_frame = cv2.GaussianBlur(start_frame, (5, 5), 0)

alarm = False
alarm_mode = False
alarm_counter = 0

def play_alarm():
    global alarm
    pygame.mixer.init()
    pygame.mixer.music.load("customer_alarm.mp3")
    print("Customer is coming")
    pygame.mixer.music.play()
    time.sleep(30)
    while pygame.mixer.music.get_busy() and alarm_mode:
        continue
    pygame.mixer.music.stop()
    alarm = False
    

while True:

    _, frame = cap.read()
    frame = imutils.resize(frame, width=500)
    
    if alarm_mode:
        frame_bw = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        frame_bw = cv2.GaussianBlur(frame_bw, (3,3), 0)

        difference = cv2.absdiff(frame_bw, start_frame)
        threshold = cv2.threshold(difference, 25, 255, cv2.THRESH_BINARY)[1]

        start_frame = frame_bw

        if threshold.sum() > 8000: # ปรับความ sensitive
            alarm_counter += 1
        else:
            if alarm_counter > 0:
                alarm_counter -= 1

        cv2.imshow("Cam", threshold)
    else:
        cv2.imshow("Cam", frame)

    if alarm_counter > 1: # ปรับเวลาของ
        if not alarm:
            alarm = True
            threading.Thread(target=play_alarm).start()

    key_pressed = cv2.waitKey(30)
    if key_pressed == ord('t'):
        alarm_mode = not alarm_mode
        alarm_counter = 0
    if key_pressed == ord('q'):
        alarm_mode = False
        break

cap.release()
cv2.destroyAllWindows()
