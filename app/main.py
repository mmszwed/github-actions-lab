from datetime import datetime, timezone

from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>DevOps Flask Lab</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #111827, #1f2937);
            color: #f9fafb;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .card {
            background: rgba(31, 41, 55, 0.95);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 24px;
            padding: 40px;
            max-width: 720px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.35);
        }
        .badge {
            display: inline-block;
            padding: 8px 14px;
            border-radius: 999px;
            background: #10b981;
            color: #052e16;
            font-weight: bold;
            margin-bottom: 20px;
        }
        h1 {
            font-size: 42px;
            margin: 0 0 16px;
        }
        p {
            color: #d1d5db;
            font-size: 18px;
            line-height: 1.6;
        }
        code {
            background: #111827;
            padding: 4px 8px;
            border-radius: 8px;
            color: #93c5fd;
        }
        .grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 16px;
            margin-top: 28px;
        }
        .box {
            background: #111827;
            padding: 18px;
            border-radius: 16px;
        }
        .box strong {
            color: #60a5fa;
        }
    </style>
</head>
<body>
    <main class="card">
        <div class="badge">CI/CD READY</div>
        <h1>DevOps Flask Lab</h1>
        <p>
            Simple Flask application prepared for GitHub Actions pipeline:
            validation, tests, Docker build, vulnerability scan and push to GHCR.
        </p>

        <div class="grid">
            <div class="box">
                <strong>Healthcheck</strong>
                <p><code>/health</code></p>
            </div>
            <div class="box">
                <strong>API info</strong>
                <p><code>/api/info</code></p>
            </div>
        </div>
    </main>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/health")
def health():
    return jsonify(
        {
            "status": "ok",
            "service": "devops-flask-lab",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    ), 200


@app.route("/api/info")
def info():
    return jsonify(
        {
            "app": "DevOps Flask Lab",
            "version": "1.0.0",
            "environment": "local",
            "pipeline": [
                "python validation",
                "unit tests",
                "docker build",
                "vulnerability scan",
                "push to ghcr",
            ],
        }
    ), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)