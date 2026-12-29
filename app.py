# Beginner Notes API built with Flask and Docker
from flask import Flask, jsonify

app = Flask(__name__)

# Notes stored in memory
notes = [
    {"id": 1, "note": "Learn Git basics"},
    {"id": 2, "note": "Build my first Dockerfile"},
    {"id": 3, "note": "Deploy an application"}
]

# Home route
@app.route("/")
def home():
    return "Welcome to My Notes App!"

# Notes route
@app.route("/notes")
def get_notes():
    return jsonify(notes)

# Health check route
@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
