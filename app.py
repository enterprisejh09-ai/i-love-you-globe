from flask import Flask, send_from_directory
from pathlib import Path

app = Flask(__name__)
ROOT = Path(__file__).resolve().parent

@app.get("/")
def home():
    return send_from_directory(ROOT, "index.html")

@app.get("/video")
def video():
    return send_from_directory(ROOT, "i_love_you_globe.mp4", mimetype="video/mp4")

@app.get("/health")
def health():
    return {"status": "ok"}
