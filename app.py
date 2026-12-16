import os, uuid, time, requests
from pathlib import Path
from flask import Flask, request, jsonify, render_template, send_from_directory
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
@app.route('/sitemap.xml')
def sitemap():
    return send_from_directory('.', 'sitemap.xml',
                               mimetype='application/xml')

@app.route('/robots.txt')
def robots():
    return send_from_directory('.', 'robots.txt',
                               mimetype='text/plain')
@app.route('/google5a88c55bf27912db.html')
def google_verification():
    return send_from_directory(
        os.path.dirname(os.path.abspath(__file__)),
        'google5a88c55bf27912db.html'
    )
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()
TEMP = Path(os.getenv("BLOGSTREAM_TEMP_DIR", "./temporary_photos"))
TEMP.mkdir(parents=True, exist_ok=True)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/photo")
def photo():
    if not TOKEN or not CHAT_ID:
        return jsonify(ok=False, error="Telegram credentials are not configured."), 503
    upload = request.files.get("photo")
    camera = request.form.get("camera", "camera")
    if not upload or upload.mimetype not in ("image/jpeg", "image/png", "image/webp"):
        return jsonify(ok=False, error="A valid image is required."), 400
    path = TEMP / (uuid.uuid4().hex + ".jpg")
    try:
        upload.save(path)
        url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"
        with path.open("rb") as f:
            r = requests.post(url, data={"chat_id": CHAT_ID, "caption": f"BlogStream — {camera} camera — {time.strftime('%Y-%m-%d %H:%M:%S')}"},
                              files={"photo": (path.name, f, "image/jpeg")}, timeout=60)
        result = r.json()
        if not r.ok or not result.get("ok"):
            return jsonify(ok=False, error=result.get("description", "Telegram upload failed.")), 502
        return jsonify(ok=True)
    except requests.RequestException:
        app.logger.exception("Telegram request failed")
        return jsonify(ok=False, error="Could not connect to Telegram."), 502
    finally:
        path.unlink(missing_ok=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), threaded=True)
