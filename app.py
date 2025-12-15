from flask_socketio import SocketIO
from flask import Flask, render_template

app = Flask(__name__)
socketio = SocketIO(app)

@app.route("/chat", methods=["GET"])
def chat():
    return render_template("index.html")

@socketio.on('message')
def handle_message(msg):
    print(f'Message: {msg}')
    socketio.emit('message', msg)

if __name__ == "__main__":
    socketio.run(app, debug=True)