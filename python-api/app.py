from datetime import datetime
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
# Allow local dev UIs (Vite default: 5173); adjust origins as needed
CORS(app, resources={r"/api/*": {"origins": ["http://localhost:5173", "http://127.0.0.1:5173", "*"]}})

@app.get("/api/hello")
def hello():
    name = request.args.get("name", "World")
    now = datetime.utcnow().isoformat() + "Z"
    return jsonify({
        "message": f"Hello, {name}!",
        "server_time": now
    })

@app.get("/")
def index():
    return jsonify({
        "status": "ok",
        "endpoints": ["/api/hello?name=YourName"]
    })

if __name__ == "__main__":
    app.run(debug=True)
