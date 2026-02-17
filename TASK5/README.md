# Task 5 – Face Detection and Recognition

## Aim
To detect and recognize human faces using computer vision techniques.

## Description
This project performs face detection and face recognition using OpenCV.
Face detection is done using Haar Cascade classifier.
Face recognition is done by training the system with face images stored
in separate folders.

Each folder represents one person and contains sample face images.
During execution, the camera detects faces and tries to recognize them
based on the trained dataset.

## Files Used
- DETECTION.py – for face detection
- RECOGNITION.py – for face recognition
- haarcascade_frontalface_default.xml – Haar Cascade model
- dataset folder – contains face images of different persons

## Technologies Used
- Python
- OpenCV
- NumPy

## How to Run
1. Ensure the dataset folder and Haar Cascade file are present
2. Run face detection using:
   python DETECTION.py
3. Run face recognition using:
   python RECOGNITION.py
4. Press Q to exit the camera window

## Output
The system detects faces and displays a rectangle.
In recognition mode, the detected face is shown with the person’s name.

## Result
The face detection and recognition system works successfully.
