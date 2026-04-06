import socket

from flask import Flask, jsonify

app = Flask(_name_)

@app.route('/')
def index():
    return jsonify({
        "host": socket.gethostname(),
        "status": "ok"
    })

if _name_ == '_main_':
    app.run(host='0.0.0.0', port=5000)   