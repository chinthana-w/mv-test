"""Subtract dot.jpg from star.jpg and write sub_result.png.

Reads both files from the current working directory, computes
cv2.subtract(star, dot), and writes sub_result.png beside them.
No window is shown.
"""
import cv2

star = cv2.imread('star.jpg')
dot = cv2.imread('dot.jpg')

sub_result = cv2.subtract(star, dot)

cv2.imwrite('sub_result.png', sub_result)
