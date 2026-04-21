from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app)

@app.route("/")
def home():
    return render_template("chat.html")

@app.route("/draw")
def draw():
    return render_template("draw.html")

@socketio.on("send_message")
def handle_message(data):
    emit("new_message", data, broadcast=True)

@socketio.on("user_joined")
def handle_join(data):
    emit("user_joined", data, broadcast=True)

@socketio.on("draw")
def handle_draw(data):
    emit("draw", data, broadcast=True, include_self=False)

@socketio.on("clear_canvas")
def handle_clear():
    emit("clear_canvas", broadcast=True)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5001))
    socketio.run(app, host="0.0.0.0", port=port, allow_unsafe_werkzeug=True)
