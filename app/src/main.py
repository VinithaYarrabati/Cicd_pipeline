from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/health")
def health():
    return jsonify(status="ok"), 200

@app.get("/")
def home():
    return jsonify(message="CI/CD Pipeline Demo - Hello!"), 200

if __name__ == "__main__":
    # For container usage, listen on all interfaces
    app.run(host="0.0.0.0", port=8080)
