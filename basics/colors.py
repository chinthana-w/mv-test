"""Mask a webcam frame with an HSV range and box the matching region.

Opens camera index 0 and, until the q key is pressed, converts each BGR
frame to HSV, builds a mask with the lower and upper bounds below, and
keeps only those pixels. The inline comment calls that range blue. The
bounds in this file are (60, 35, 140) and (180, 255, 255). Draws the
mask's bounding rectangle on the frame in BGR (0, 150, 255) and shows
three windows: frame, mask, and result. Then destroys the windows and
releases the camera.
"""
import cv2, numpy as np

cap = cv2.VideoCapture(0)

 
while(1):
    _, frame = cap.read()
    # It converts the BGR color space of image to HSV color space
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
     
    # Threshold of blue in HSV space
    lower_blue = np.array([60, 35, 140])
    upper_blue = np.array([180, 255, 255])
 
    # preparing the mask to overlay
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
     
    # The black region in the mask has the value of 0,
    # so when multiplied with original image removes all non-blue regions
    result = cv2.bitwise_and(frame, frame, mask = mask)
    
    (x,y,w,h) = cv2.boundingRect(mask)
    cv2.rectangle(frame, (x,y), (x+w,y+h), (0,150,255), 5)
 
    cv2.imshow('frame', frame)
    cv2.imshow('mask', mask)
    cv2.imshow('result', result)
     
    if cv2.waitKey(100) & 0xFF == ord('q'):
        break
 
cv2.destroyAllWindows()
cap.release()
