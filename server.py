"""Flask web application for emotion detection using IBM Watson NLP."""

from flask import Flask, render_template, request

from EmotionDetection import emotion_detector


# Initialize the Flask application
app = Flask(__name__)


@app.route("/")
def home():
    """Render the main emotion detection webpage."""
    return render_template("index.html")


@app.route("/emotionDetector")
def detect_emotion():
    """Analyze user input and return the formatted emotion detection results."""

    # Retrieve the text submitted by the user
    text_to_analyze = request.args.get("textToAnalyze", "")

    # Call the emotion detection function
    response = emotion_detector(text_to_analyze)

    # Handle invalid input
    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    # Format the emotion detection results
    formatted_response = (
        "For the given statement, the system response is "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )

    return formatted_response


# Run the Flask application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    