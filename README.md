# AI Bicep Curl Counter

A real-time bicep curl counter that uses computer vision to track arm movement and automatically count reps, no wearable sensors required.

## How it works

The program uses MediaPipe's pose estimation model to detect key body landmarks (shoulder, elbow, wrist) from a live webcam feed. It calculates the angle at the elbow joint frame by frame using these coordinates, then tracks that angle through a full range of motion. A rep is counted each time the arm transitions from an extended position to a contracted position and back, using angle thresholds to avoid false counts from partial movements.

OpenCV handles the video capture, frame processing, and on-screen overlay showing the live angle, rep count, and pose skeleton.

## Tech stack

- Python
- OpenCV
- MediaPipe

## Demo

[Add a screenshot or short gif here showing the counter running with the pose overlay visible]

## Running it

```bash
pip install -r requirements.txt
python bicep_counter.py
```

## What I learned / next steps

Working on this taught me how to translate raw pose landmark coordinates into usable geometric logic (joint angles) for real-time classification. Next steps I'm considering: adding form-correction feedback (flagging elbow drift or incomplete reps) and expanding to track additional exercises.
