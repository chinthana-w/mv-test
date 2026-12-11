"""Run a cascade classifier, label each detection, and write img.png.

Requires --first / -f. Converts that image to grayscale and calls
CascadeClassifier on args["cascade"], then detectMultiScale with
scaleFactor 1.3, minNeighbors 10, and minSize (750, 750). The argument
parser never defines a cascade argument, so after --first parses
successfully the lookup args["cascade"] has no matching key. The loop
labels each detection "Cat #N" in BGR (0, 0, 255); the comment on that
loop calls them cat faces. Writes img.png in the current working
directory. No cascade file is in this directory.
"""
#  imports
import argparse, imutils, cv2

# add arguments
ap = argparse.ArgumentParser()
ap.add_argument("-f", "--first", required=True, help="first input image")

args = vars(ap.parse_args())

# read image
img = cv2.imread(args["first"])
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    
# The parser never adds "cascade", so this key is missing after a normal parse.
detector = cv2.CascadeClassifier(args["cascade"])
rects = detector.detectMultiScale(gray, scaleFactor=1.3,
	minNeighbors=10, minSize=(750, 750))

# loop over the cat faces and draw a rectangle surrounding each
for (i, (x, y, w, h)) in enumerate(rects):
	cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 2)
	cv2.putText(img, "Cat #{}".format(i + 1), (x, y - 10),
		cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 255), 2)
# show the detected cat faces

cv2.imwrite("img.png", img)
