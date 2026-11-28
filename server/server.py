from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config["SECRET_KEY"] = "myfkcingkeypissoff"
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route("/")
def index():
    return render_template("index.html")

@socketio.on("screen_frame")
def handle_frame(data):
    socketio.emit("update_screen", data)

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)