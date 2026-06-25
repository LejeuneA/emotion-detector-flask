# Emotion Detector

Emotion Detector is a Flask web application that sends English text to the IBM
Watson NLP EmotionPredict service and reports scores for anger, disgust, fear,
joy, and sadness, together with the dominant emotion.

## Setup and run

```powershell
python -m pip install -r requirements.txt
python server.py
```

Open `http://127.0.0.1:5000` in a browser.

## Verification

```powershell
python -m unittest -v
pylint server.py EmotionDetection test_emotion_detection.py
```

## Submission evidence

The terminal output and rubric-ready code snippets are collected in
`SUBMISSION.md`. The required interface screenshots are stored in the project
root as `6b_deployment_test.png` and `7c_error_handling_interface.png`.
