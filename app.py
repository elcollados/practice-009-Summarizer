from dotenv import load_dotenv
from flask import Flask, render_template, request
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from werkzeug.middleware.proxy_fix import ProxyFix
from google import genai
import os

load_dotenv()

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1)
limiter = Limiter(get_remote_address, app=app, storage_uri="memory://")
client = genai.Client()


LENGTHS = {
    "short": "1 sentence",
    "medium": "3 sentences",
    "long": "6 sentences"
}

MAX_CHARS = 1000

def summarize(text, length):
    try:
        response = client.models.generate_content(
           model="gemini-3.5-flash-lite",
           contents="Summarize this in " + length + ". Reply with the summary only:\n\n" + text,
        )
        if response.text is None:
            return "No summary came back. Try again."
        return response.text
    except Exception as error:
       print("Gemini error: ", error)
       return "Something went wrong. Please try again."


@app.route("/", methods=["GET", "POST"])
@limiter.limit("10 per minute", methods=["POST"])
def home():
    result = ""
    user_text = ""
    length = "medium"
    if request.method == "POST":
        user_text = request.form.get("user_text", "").strip().replace("\r\n", "\n")
        length = request.form.get("length", "medium")
        if length not in LENGTHS:
            length = "medium"
        if user_text == "":
            result = "Please paste some text."
        elif len(user_text) > MAX_CHARS:
            result = "Text is too long. Maximum is 1000 characters."
        else:
            result = summarize(user_text, LENGTHS[length])
    return render_template("index.html", result=result, user_text=user_text, length=length)

@app.errorhandler(429)
def too_many_requests(error):
    return render_template(
        "index.html",
        result="Too many requests. Wait a minute and try again.",
        user_text="",
        length="medium",
    ), 429

if __name__ == "__main__":
   app.run(debug=os.environ.get("FLASK_DEBUG") == "1")