"""Grayscale road.jpg, threshold it, and write thresh.png.

Reads road.jpg from the current working directory, converts BGR to gray,
and calls cv2.threshold with threshold 120, max value 255, and
THRESH_BINARY combined with THRESH_OTSU. The returned threshold (ret)
is unused. Writes thresh.png. No window is shown.
"""
import cv2

img = cv2.imread('road.jpg')

img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

ret, thresh = cv2.threshold(img, 120, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

cv2.imwrite('thresh.png', thresh)
