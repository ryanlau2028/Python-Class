from flask import Flask, render_template, request, redirect
from datetime import datetime

app = Flask(__name__)

messages = []

@app.route("/")
def home():
    return render_template("index.html", messages=messages)

@app.route("/post", methods=["POST"])
def post():
    name = request.form.get("name", "Anonymous")
    text = request.form.get("message", "").strip()
    if text:
        messages.append({
            "name": name,
            "text": text,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M")
        })
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
