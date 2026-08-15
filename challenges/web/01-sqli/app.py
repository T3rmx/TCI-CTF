import os
import sqlite3

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = os.environ["WEB01_SECRET"]
with open("/flag/flag.txt") as _f:
    FLAG = _f.read().strip()
DB = os.environ.get("WEB01_DB", "/data/app.db")


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    import os as _os
    _os.makedirs(_os.path.dirname(DB), exist_ok=True)
    conn = sqlite3.connect(DB)
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        );
        INSERT OR IGNORE INTO users (id, username, password) VALUES (1, 'alice', 'Password123!');
        INSERT OR IGNORE INTO users (id, username, password) VALUES (2, 'bob', 'hunter2');
        """
    )
    conn.commit()
    conn.close()


@app.route("/")
def index():
    if session.get("user"):
        return redirect(url_for("dashboard"))
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    conn = get_db()
    try:
        query = (
            f"SELECT * FROM users WHERE username = '{username}' "
            f"AND password = '{password}'"
        )
        row = conn.execute(query).fetchone()
    except Exception:
        conn.close()
        return render_template("login.html", error="Database error")
    conn.close()
    if row is None:
        return render_template("login.html", error="Invalid credentials")
    session["user"] = row["username"]
    session["uid"] = row["id"]
    return redirect(url_for("dashboard"))


@app.route("/dashboard")
def dashboard():
    if not session.get("user"):
        return redirect(url_for("index"))
    return render_template("dashboard.html", user=session["user"], flag=FLAG)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8001)
