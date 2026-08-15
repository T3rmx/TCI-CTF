import os
import sqlite3

from flask import Flask, g, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = os.environ["WEB02_SECRET"]
with open("/flag/flag.txt") as _f:
    FLAG = _f.read().strip()
DB = os.environ.get("WEB02_DB", "/data/app.db")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    os.makedirs(os.path.dirname(DB), exist_ok=True)
    conn = sqlite3.connect(DB)
    conn.executescript(
        f"""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL,
            password TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            body TEXT NOT NULL
        );
        INSERT OR IGNORE INTO users (id, username, password) VALUES (1, 'alice', 'Password123!');
        INSERT OR IGNORE INTO users (id, username, password) VALUES (2, 'bob', 'B0b_is_s3cret');
        INSERT OR IGNORE INTO notes (id, user_id, title, body)
            VALUES (1, 1, 'Grocery list', 'milk, eggs, bread');
        INSERT OR IGNORE INTO notes (id, user_id, title, body)
            VALUES (2, 2, 'private', '{FLAG}');
        """
    )
    conn.commit()
    conn.close()


@app.route("/")
def index():
    if session.get("uid"):
        return redirect(url_for("notes"))
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    row = get_db().execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password),
    ).fetchone()
    if row is None:
        return render_template("login.html", error="Invalid credentials")
    session["uid"] = row["id"]
    session["user"] = row["username"]
    return redirect(url_for("notes", user_id=row["id"]))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


@app.route("/notes")
def notes():
    if not session.get("uid"):
        return redirect(url_for("index"))
    user_id = request.args.get("user_id", session["uid"])
    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        user_id = session["uid"]
    rows = get_db().execute(
        "SELECT * FROM notes WHERE user_id = ?", (user_id,)
    ).fetchall()
    return render_template(
        "notes.html",
        user=session["user"],
        uid=session["uid"],
        view_uid=user_id,
        notes=rows,
    )


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8002)
