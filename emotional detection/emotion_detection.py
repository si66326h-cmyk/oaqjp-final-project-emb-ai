"""Detect emotions in text using the Watson NLP library."""
import requests


def emotion_detector(text_to_analyze):
    """Send the text to Watson NLP and return the response text."""
    url = ("https://sn-watson-emotion.labs.skills.network/v1/"
           "watson.runtime.nlp.v1/NlpService/EmotionPredict")
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(url, json=payload, headers=headers, timeout=10)
    return response.text