import requests
import json

def emotion_detector(text_to_analyze):

    # Define the API URL
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'

    # Set the required model ID
    header = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    # Define the JSON input
    json_input = {"raw_document": {"text": text_to_analyze}}

    # Make a POST request to the API
    response = requests.post(url, json=json_input, headers=header)

    # Print the status code of the first response
    print(response.status_code)

    # Handle successful response
    if response.status_code == 200:

        result = json.loads(response.text)

        emotions = result['emotionPredictions'][0]['emotion']

        anger_score = emotions['anger']
        disgust_score = emotions['disgust']
        fear_score = emotions['fear']
        joy_score = emotions['joy']
        sadness_score = emotions['sadness']

        dominant_emotion = max(emotions, key=emotions.get)

    # Handle internal server error
    elif response.status_code in (400, 500):

        anger_score = None
        disgust_score = None
        fear_score = None
        joy_score = None
        sadness_score = None
        dominant_emotion = None

    # Handle other unexpected status codes
    else:

        print(f"Unexpected status code: {response.status_code}")

        anger_score = None
        disgust_score = None
        fear_score = None
        joy_score = None
        sadness_score = None
        dominant_emotion = None

    # Return the formatted dictionary
    return {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score,
        'dominant_emotion': dominant_emotion
    }