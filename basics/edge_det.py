"""Smooth road.jpg, run Canny edge detection, and write edges.png.

Reads road.jpg from the current working directory, applies a bilateral
filter (diameter 9, sigmaColor 75, sigmaSpace 75), then Canny with
thresholds 10 and 50. Writes edges.png. No window is shown.
"""
import cv2

img = cv2.imread('road.jpg')

blurred = cv2.bilateralFilter(img, 9, 75, 75)
edges = cv2.Canny(blurred, 10, 50)

cv2.imwrite('edges.png', edges)
