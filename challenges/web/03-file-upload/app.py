import os

from flask import Flask, abort, render_template, render_template_string, request, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)
with open("/flag/flag.txt") as _f:
    FLAG = _f.read().strip()
UPLOAD_DIR = os.environ.get("WEB03_UPLOAD_DIR", "/app/uploads")
FLAG_FILE = os.environ.get("WEB03_FLAG_FILE", "/app/flag.txt")
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".txt", ".md", ".html"}

os.makedirs(UPLOAD_DIR, exist_ok=True)
with open(FLAG_FILE, "w") as f:
    f.write(FLAG + "\n")


@app.route("/")
def index():
    return render_template("upload.html")


@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    if file is None or file.filename == "":
        return render_template("upload.html", error="No file selected")

    filename = secure_filename(file.filename)
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        return render_template("upload.html", error=f"Extension .{ext} is not allowed")

    file.save(os.path.join(UPLOAD_DIR, filename))
    return render_template("upload.html", message=f"Uploaded {filename}. View your report at /report/{filename}")


@app.route("/report/<path:filename>")
def report(filename):
    filename = secure_filename(filename)
    if not filename:
        abort(404)
    path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.isfile(path):
        abort(404)
    with open(path) as f:
        content = f.read()
    return render_template_string(content)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8003)
