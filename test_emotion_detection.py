"""Unit tests for the EmotionDetection package."""

import unittest
from unittest.mock import Mock, patch

from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Verify the five required dominant emotions and blank-input handling."""

    @staticmethod
    def _watson_response(dominant_emotion):
        scores = {
            "anger": 0.02,
            "disgust": 0.03,
            "fear": 0.04,
            "joy": 0.05,
            "sadness": 0.06,
        }
        scores[dominant_emotion] = 0.90
        response = Mock(status_code=200)
        response.json.return_value = {
            "emotionPredictions": [{"emotion": scores}]
        }
        return response

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_required_emotions(self, mock_post):
        """The course's five sample sentences have the expected result."""
        cases = {
            "I am glad this happened": "joy",
            "I am really mad about this": "anger",
            "I feel disgusted just hearing about this": "disgust",
            "I am so sad about this": "sadness",
            "I am really afraid that this will happen": "fear",
        }
        for sentence, expected in cases.items():
            with self.subTest(sentence=sentence):
                mock_post.return_value = self._watson_response(expected)
                self.assertEqual(
                    emotion_detector(sentence)["dominant_emotion"], expected
                )

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_blank_input(self, mock_post):
        """A Watson 400 response produces the required None-valued result."""
        mock_post.return_value = Mock(status_code=400)
        expected = {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }
        self.assertEqual(emotion_detector(""), expected)


if __name__ == "__main__":
    unittest.main()
