import os
import sqlite3

from flask import current_app, g

SCHEMA = """
CREATE TABLE IF NOT EXISTS challenges (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    difficulty TEXT NOT NULL,
    points INTEGER NOT NULL,
    kind TEXT NOT NULL,
    description TEXT NOT NULL,
    objective TEXT NOT NULL,
    target TEXT NOT NULL,
    rules TEXT NOT NULL,
    hints TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS flags (
    challenge_id TEXT PRIMARY KEY REFERENCES challenges(id),
    value TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS submissions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    challenge_id TEXT NOT NULL,
    correct INTEGER NOT NULL,
    submitted_at TEXT NOT NULL DEFAULT (datetime('now'))
);
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DB_PATH"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(_exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(app):
    from .challenges import CHALLENGES

    os.makedirs(os.path.dirname(app.config["DB_PATH"]), exist_ok=True)

    for flag_env in app.config["REQUIRED_FLAGS"]:
        if not os.environ.get(flag_env):
            raise RuntimeError(f"Missing required environment variable: {flag_env}")

    db = sqlite3.connect(app.config["DB_PATH"])
    try:
        db.executescript(SCHEMA)
        for cid, meta in CHALLENGES.items():
            db.execute(
                """INSERT INTO challenges
                   (id, name, category, difficulty, points, kind,
                    description, objective, target, rules, hints)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?)
                   ON CONFLICT(id) DO UPDATE SET
                     name=excluded.name, category=excluded.category,
                     difficulty=excluded.difficulty, points=excluded.points,
                     kind=excluded.kind, description=excluded.description,
                     objective=excluded.objective, target=excluded.target,
                     rules=excluded.rules, hints=excluded.hints""",
                (
                    cid,
                    meta["name"],
                    meta["category"],
                    meta["difficulty"],
                    meta["points"],
                    meta["kind"],
                    meta["description"],
                    meta["objective"],
                    meta["target"],
                    meta["rules"],
                    "\n".join(meta.get("hints", [])),
                ),
            )
        for flag_env in app.config["REQUIRED_FLAGS"]:
            cid = flag_env.split("_", 1)[1].lower()
            db.execute(
                "INSERT INTO flags (challenge_id, value) VALUES (?, ?) "
                "ON CONFLICT(challenge_id) DO UPDATE SET value=excluded.value",
                (cid, os.environ[flag_env]),
            )
        db.commit()
    finally:
        db.close()

    app.teardown_appcontext(close_db)


def list_challenges():
    return get_db().execute(
        "SELECT * FROM challenges ORDER BY category, id"
    ).fetchall()


def get_challenge(challenge_id):
    return get_db().execute(
        "SELECT * FROM challenges WHERE id = ?", (challenge_id,)
    ).fetchone()


def get_flag(challenge_id):
    row = get_db().execute(
        "SELECT value FROM flags WHERE challenge_id = ?", (challenge_id,)
    ).fetchone()
    return row["value"] if row else None


def record_submission(challenge_id, correct):
    get_db().execute(
        "INSERT INTO submissions (challenge_id, correct) VALUES (?, ?)",
        (challenge_id, 1 if correct else 0),
    )
    get_db().commit()


def solved_ids():
    rows = get_db().execute(
        "SELECT DISTINCT challenge_id FROM submissions WHERE correct = 1"
    ).fetchall()
    return {r["challenge_id"] for r in rows}


def total_score():
    solved = solved_ids()
    if not solved:
        return 0
    placeholders = ",".join("?" for _ in solved)
    rows = get_db().execute(
        f"SELECT SUM(points) AS total FROM challenges WHERE id IN ({placeholders})",
        tuple(solved),
    ).fetchone()
    return rows["total"] or 0
