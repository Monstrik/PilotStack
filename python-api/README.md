Python API (Flask)

A minimal Flask API exposing two endpoints:
- `GET /` — simple health/status payload
- `GET /api/hello?name=YourName` — returns a greeting and server UTC time

Run locally
```
python -m venv .venv
# Windows: .venv\Scripts\activate   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --debug
```

Notes
- CORS is enabled for `/api/*` to allow the local Vite dev server (port 5173) to call the API.
- Default listen is `http://127.0.0.1:5000`.
