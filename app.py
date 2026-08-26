from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# Deliberately small wordlist so the exercise fits a short workshop.
PASSWORD = "orbit"
ATTEMPTS = {"count": 0}


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/check")
def check_password():
    guess = request.get_json(silent=True) or {}
    candidate = str(guess.get("password", ""))
    ATTEMPTS["count"] += 1
    if candidate == PASSWORD:
        return jsonify(ok=True, message="Access granted. You found the weak password.", attempts=ATTEMPTS["count"])
    return jsonify(ok=False, message="Access denied. Try another candidate.", attempts=ATTEMPTS["count"])


@app.post("/reset")
def reset():
    ATTEMPTS["count"] = 0
    return jsonify(ok=True)


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8003)