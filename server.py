"""
This module initiates the emotion detection application
using Flask and deploys it on localhost:5000
"""

# Import required Flask components
from flask import Flask, render_template, request

# Import the emotion detector function
from EmotionDetection.emotion_detection import emotion_detector

# Initialize the Flask app
app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def sent_analyzer():
    """
    Receives text from the HTML interface and performs emotion
    detection, returning emotion scores and the dominant emotion.
    """

    # Get text from the HTML interface
    text_to_analyze = request.args.get('textToAnalyze', '')

    # Check for empty input or whitespace
    if not text_to_analyze.strip():
        return "Invalid text! Please try again!"

    # Call the emotion detector
    response = emotion_detector(text_to_analyze)

    # Check for an invalid API response
    if response is None or response.get('dominant_emotion') is None:
        return "Invalid text! Please try again!"

    # Extract emotion scores
    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']
    dominant_emotion = response['dominant_emotion']

    # Return formatted response
    return (
        f"For the given statement, the system response is "
        f"'anger': {anger}, "
        f"'disgust': {disgust}, "
        f"'fear': {fear}, "
        f"'joy': {joy} and "
        f"'sadness': {sadness}. "
        f"The dominant emotion is <strong>{dominant_emotion}</strong>."
    )


@app.route("/")
def render_index_page():
    """Render the main application page."""
    return render_template("index.html")


if __name__ == "__main__":
    # Run the Flask application on localhost:5000
    app.run(host="localhost", port=5000)
    