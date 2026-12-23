from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Notes API is running", "status": "ok"})

@app.route("/notes")
def notes():
    return jsonify([{"id": 1, "title": "First note"}])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
