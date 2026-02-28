# OpenCV-Lane-Detection

A computer vision-based lane detection project using Python and OpenCV. This repository demonstrates how to isolate lane lines from video footage and apply a perspective warp (bird's-eye view) to analyze the road curvature.

## Project Structure

- `run_algo.py`: The main, headless script that processes the footage and generates an `output_lane_detection.mp4` video containing the original view, the threshold mask, and the warped perspective stacked together.
- `LaneDetectionModule.py`: A module version of the lane detection pipeline intended for use with real-time GUI trackbars.
- `utils.py`: Contains utility functions to assist the main pipeline, including color HSV thresholding, perspective warping (`warpImg`), and dynamic trackbar initialization for parameter tuning on the fly.
- `ColorPickerScript.py`: A utility script to help find the correct HSV values for isolating the lane lines (white/yellow) by displaying trackbars and live masking previews.
- `vid.mp4`, `samplev.mp4`, `samplevid.mp4`: Sample test video footage for tuning and processing.

## How the Algorithm Works

1. **Thresholding**: 
   Video frames are converted from BGR scale into an HSV color format. Using targeted color boundaries (e.g., bright white `[0, 0, 200]`), a binary mask is generated. This isolates the physical lane markers from the rest of the road environment.

2. **Perspective Warping (Bird's-Eye View)**:
   A Region of Interest (ROI) is defined using camera perspective coordinates. By utilizing OpenCV's `getPerspectiveTransform`, this 2D plane is projected from top-down so the curve of the lanes can be seen in a normalized environment where they appear parallel.

## Requirements

Ensure you have Python 3.x installed. Then, install the required dependencies:

```bash
pip install opencv-python numpy
```

## Usage

To run the complete pipeline headless on `vid.mp4` and to watch the algorithm work:

```bash
python run_algo.py
```
This generates `output_lane_detection.mp4`, which visualizes the entire process side-by-side.

Alternatively, if you wish to configure live color parameters via trackbars on your footage:
```bash
python ColorPickerScript.py
```

## License

This project is licensed under the MIT License - see the `LICENSE` file for details.
