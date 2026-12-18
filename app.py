
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/detect", methods=["POST"])
def detect():
    email = request.form.get("email", "")

    suspicious_words = [
        "winner", "prize", "password",
        "bank account", "click here",
        "urgent", "free money"
    ]

    if any(word in email.lower() for word in suspicious_words):
        result = "Suspicious Email"
    else:
        result = "Likely Legitimate Email"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
