import os
from flask import Flask, render_template, request
from predict import analyze

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 200 * 1024

@app.errorhandler(413)
def too_big(e):
    return render_template("index.html", result=None,
        error="Text is too long. Please paste a shorter job description."), 413

@app.route("/", methods=["GET", "POST"])
def home():
    result, error = None, None
    if request.method == "POST":
        text = request.form.get("text", "").strip()[:10000]
        email = request.form.get("email", "").strip()[:200]
        url = request.form.get("url", "").strip()[:500]
        if len(text) < 30:
            error = "Please paste the full job description (at least 30 characters)."
        else:
            try:
                result = analyze(text, email, url)
            except Exception:
                app.logger.exception("analyze failed")
                error = "Something went wrong. Please try again."
    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=os.environ.get("DEBUG") == "1")