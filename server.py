"""
Flask server for Emotion Detector application.
Handles incoming requests and returns emotion analysis results.
"""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def emot_detector():
    """
    Handle GET requests to /emotionDetector.
    Retrieves text from query parameters, calls emotion_detector,
    and returns formatted emotion analysis response.
    """
    # Retrieve the text to analyze from the request arguments
    text_to_analyze = request.args.get('textToAnalyze')

    # Pass the text to the emotion detector function and store the response
    response = emotion_detector(text_to_analyze)

    emotions = ['anger', 'disgust', 'fear', 'joy', 'sadness']
    # Build the formatted string of emotion scores
    emotion_scores_str = ", ".join(
        f"'{emotion}': {response[emotion]}" for emotion in emotions if emotion in response
    )

    dominant_emotion = response.get('dominant_emotion', 'unknown')

    if dominant_emotion is None:
        return "Invalid text! Please try again!"

    return (f"For the given statement, the system response is {emotion_scores_str}. "
            f"The dominant emotion is <b>{dominant_emotion}</b>.")

@app.route("/")
def render_index_page():
    """
    Handle GET requests to / (home page)
    """
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
