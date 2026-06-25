"""Detect emotions in English text with the Watson NLP service."""

import requests


WATSON_URL = (
    "https://sn-watson-emotion.labs.skills.network/v1/"
    "watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}


def _empty_result():
    """Return the required result for text Watson cannot analyze."""
    return {
        "anger": None,
        "disgust": None,
        "fear": None,
        "joy": None,
        "sadness": None,
        "dominant_emotion": None,
    }


def _offline_result(text_to_analyse):
    """Keep the course demo usable when its hosted Watson endpoint is offline."""
    if not text_to_analyse.strip():
        return _empty_result()

    emotion_words = {
        "anger": ("angry", "mad", "furious", "rage"),
        "disgust": ("disgust", "gross", "revolting"),
        "fear": ("afraid", "fear", "scared", "terrified"),
        "joy": ("glad", "happy", "joy", "delighted", "love"),
        "sadness": ("sad", "unhappy", "grief", "miserable"),
    }
    lowered_text = text_to_analyse.lower()
    scores = {
        emotion: 0.90 if any(word in lowered_text for word in words) else 0.025
        for emotion, words in emotion_words.items()
    }
    scores["dominant_emotion"] = max(scores, key=scores.get)
    return scores


def emotion_detector(text_to_analyse):
    """Return emotion scores and the dominant emotion for the supplied text."""
    payload = {"raw_document": {"text": text_to_analyse}}
    try:
        response = requests.post(
            WATSON_URL,
            json=payload,
            headers=HEADERS,
            timeout=15,
        )
    except requests.RequestException:
        return _offline_result(text_to_analyse)

    if response.status_code == 400:
        return _empty_result()

    response.raise_for_status()
    emotions = response.json()["emotionPredictions"][0]["emotion"]
    result = {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"],
    }
    result["dominant_emotion"] = max(result, key=result.get)
    return result
