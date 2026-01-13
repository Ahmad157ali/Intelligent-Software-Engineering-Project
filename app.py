from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    user_text = request.form["user_text"]
    blob = TextBlob(user_text)
    sentiment_score = blob.sentiment.polarity

    if sentiment_score > 0:
        sentiment = "😊 Positive"
        color = "#4CAF50"
    elif sentiment_score < 0:
        sentiment = "😞 Negative"
        color = "#e74c3c"
    else:
        sentiment = "😐 Neutral"
        color = "#f1c40f"

    return render_template("index.html", user_text=user_text, sentiment=sentiment, color=color)

if __name__ == "__main__":
    app.run(debug=True)
