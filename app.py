from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def welcome():
    return jsonify(message="Welcome to Company Application")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)