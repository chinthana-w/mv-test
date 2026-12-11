# mv-test

Small standalone OpenCV scripts for trying image operations. There is no
application, test suite, dependency pin, or recorded result in this
repository. Each script is a short example you run yourself.

The scripts and sample images are on the `init` branch. The default
branch, `main`, only contains `.gitignore` from the initial commit.

Latest commit on `init` before this documentation pass: `6975008`
("added basics", 18 Sep 2022).

## Layout

| Path | What it contains |
| --- | --- |
| `basics/` | Image arithmetic, a webcam HSV mask, Canny edges, dilate/erode, drawing, and thresholding. These scripts read and write files in the working directory. |
| `object_detect/hog_test.py` | HOG person detector plus non-maxima suppression. The image path is a command-line argument. |
| `rotate/rotate.py` | Rotates one image in 15° steps with `imutils.rotate` and `imutils.rotate_bound`, and shows each frame. |
| `rotate/edge.py` | Loads a cascade classifier and writes `img.png`. As written, a normal run does not get that far. See limitations. |
| `similarity_check/similarity.py` | Structural similarity (SSIM) of two images, then rectangles around difference contours. |

Checked-in images next to the `basics/` scripts:

| File | Role in the scripts |
| --- | --- |
| `basics/star.jpg`, `basics/dot.jpg` | Inputs to `add_sub.py` (both 300×168 JPEG). |
| `basics/sub_result.png` | Output name used by `add_sub.py` (300×168 PNG). |
| `basics/road.jpg` | Input to `edge_det.py`, `erosion.py`, `rect.py`, and `thresholding.py` (2400×1603 JPEG). |
| `basics/edges.png`, `basics/thresh.png` | Output names used by `edge_det.py` and `thresholding.py` (2400×1603 grayscale PNG). |
| `basics/dilated.png`, `basics/eroded.png`, `basics/eroded_and_dilated.png`, `basics/img_out.png` | Output names used by `erosion.py` and `rect.py` (2400×1603 RGB PNG). |

`object_detect/p1.png` and `rotate/p1.png` are byte-identical 3024×4032 RGBA PNGs (15,279,499 bytes each). Neither script hardcodes that filename. `similarity_check/p1.png` and `similarity_check/p2.png` are 258×167 RGBA PNGs, also only useful as arguments you pass in.

`.DS_Store` files are committed at the repo root and in `basics/`, `object_detect/`, `rotate/`, and `similarity_check/`.

## Requirements

Nothing in the repo pins versions. There is no `requirements.txt`. Imports used:

| Package | Scripts |
| --- | --- |
| `opencv-python` (`cv2`) | Every script. |
| `numpy` | `basics/colors.py`, `basics/erosion.py`, `object_detect/hog_test.py`. |
| `imutils` | `basics/rect.py` (imported, never referenced), `object_detect/hog_test.py` (`imutils.resize` and `non_max_suppression`; `imutils.paths` is imported and not referenced), `rotate/edge.py` (imported, never referenced), `rotate/rotate.py`, `similarity_check/similarity.py`. |
| `scikit-image` | `similarity_check/similarity.py` (`skimage.metrics.structural_similarity`). |

`argparse` is from the standard library. `object_detect/hog_test.py` also has `from __future__ import print_function`. No Python version is declared.

Scripts that call `cv2.imshow` need a display. `basics/colors.py` also opens camera index 0.

## How to run

Run the `basics/` scripts with that directory as the current working directory. They open files by bare name (`road.jpg`, `star.jpg`, `dot.jpg`).

```bash
cd basics
python add_sub.py         # writes sub_result.png
python edge_det.py        # writes edges.png
python erosion.py         # writes dilated.png, eroded.png, eroded_and_dilated.png
python rect.py            # prints size and one pixel, writes img_out.png
python thresholding.py    # writes thresh.png
python colors.py          # webcam windows; press q to quit
```

From the repo root, the other scripts take paths as flags:

```bash
python object_detect/hog_test.py --image object_detect/p1.png
python rotate/rotate.py --first rotate/p1.png
python similarity_check/similarity.py --first similarity_check/p1.png --second similarity_check/p2.png
```

`hog_test.py`, `rotate.py`, and `similarity.py` call `cv2.waitKey(0)`, so each window waits for a key press. `similarity.py` also prints a line of the form `SSIM: <score>`. This repository does not record that score.

`rotate/edge.py` is documented under limitations. Do not expect the command `python rotate/edge.py --first rotate/p1.png` to write `img.png`.

Re-running the `basics/` scripts overwrites the PNG files already committed there. This documentation pass did not run the scripts.

## What each script does

- `basics/add_sub.py` — `cv2.subtract(star, dot)` and save. No window.
- `basics/colors.py` — loop on `cv2.VideoCapture(0)`. Convert BGR to HSV, mask with lower `(60, 35, 140)` and upper `(180, 255, 255)`. The comment in the file calls this a blue threshold. `cv2.boundingRect` on the mask is drawn on the frame. Windows are titled `frame`, `mask`, and `result`. Quit with `q`, then `destroyAllWindows` and `release`.
- `basics/edge_det.py` — bilateral filter `(9, 75, 75)`, then Canny thresholds `10` and `50`.
- `basics/erosion.py` — 5×5 kernel of ones, one iteration each of dilate, erode, and dilate-of-erode.
- `basics/rect.py` — print height, width, and BGR at `[100, 100]`. Draw a rectangle `(1000, 1000)`–`(1350, 1250)` and the text `This is an orange box` at `(1010, 980)`, both in BGR `(0, 150, 255)`.
- `basics/thresholding.py` — BGR to gray, then `cv2.threshold` with `120`, max `255`, and `THRESH_BINARY + THRESH_OTSU`. The returned threshold is stored in `ret` and not used.
- `object_detect/hog_test.py` — `cv2.HOGDescriptor_getDefaultPeopleDetector`, resize width to `min(400, image width)`, `detectMultiScale` with `winStride=(4, 4)`, `padding=(8, 8)`, `scale=1.05`, then `non_max_suppression` with `overlapThresh=0.65`.
- `rotate/rotate.py` — angles `range(0, 360, 15)`. First loop: `imutils.rotate`, window title `Rotated (Problematic)`. Second loop: `imutils.rotate_bound`, window title `Rotated (Correct)`.
- `rotate/edge.py` — see limitations. The detection call uses `scaleFactor=1.3`, `minNeighbors=10`, `minSize=(750, 750)`. Labels use `Cat #{n}`.
- `similarity_check/similarity.py` — grayscale SSIM with `full=True`, difference times 255 cast to `uint8`, threshold `THRESH_BINARY_INV | THRESH_OTSU`, external contours, rectangles on both images.

## Status and limitations

- Playground only. The repo stores no accuracy figures, and this file does not add any.
- No tests, no CI workflow, no license file, and no package metadata.
- Image paths in `basics/` are relative to the process working directory. From any other directory those scripts do not find `road.jpg`, `star.jpg`, or `dot.jpg`.
- The scripts do not check that `cv2.imread` or the camera read succeeded. A missing file or a failed camera leaves a later line to fail on `None`.
- `basics/rect.py` imports `imutils` and does not use it. `object_detect/hog_test.py` imports `imutils.paths` and does not use it. `rotate/edge.py` imports `imutils` and does not use it. Those imports still require the package to be installed.
- `rotate/edge.py` reads `args["cascade"]`, but `add_argument` is only called for `--first` / `-f`. After argparse accepts `--first`, that lookup raises `KeyError`. There is no cascade XML in the repo. `img.png` is not checked in, because the script has no successful output here.
- `similarity_check/similarity.py` passes the two grayscale images to SSIM without resizing them or comparing their shapes.
- `basics/colors.py` is an infinite loop until `q`. It needs a camera on index 0 and a display.
- Sample outputs under `basics/` are already in git. Running those scripts again replaces the files in your working tree.
- `object_detect/p1.png` and `rotate/p1.png` make a clone of this branch large (about 15 MB each, same bytes).
