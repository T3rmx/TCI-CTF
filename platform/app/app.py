import logging
import threading

from flask import Flask, abort, jsonify, render_template, request

from . import config
from . import db
from .challenges import CHALLENGES
from .flagchecker import init_flag_hashes, verify
from .reset import reset_challenge

log = logging.getLogger("app")


def create_app():
    app = Flask(__name__)
    app.config.from_object(config.Config)
    app.challenges = CHALLENGES

    db.init_db(app)
    init_flag_hashes(app.config["FLAG_HASHES"])

    @app.route("/")
    def index():
        challenges = db.list_challenges()
        solved = db.solved_ids()
        score = db.total_score()
        grouped = {}
        for c in challenges:
            grouped.setdefault(c["category"], []).append(c)
        return render_template(
            "index.html",
            grouped=grouped,
            solved=solved,
            score=score,
        )

    @app.route("/challenge/<challenge_id>")
    def challenge_page(challenge_id):
        c = db.get_challenge(challenge_id)
        if c is None:
            abort(404)
        return render_template(
            "challenge.html",
            c=c,
            meta=app.challenges.get(challenge_id) or {},
            hints=c["hints"].split("\n") if c["hints"] else [],
            solved=challenge_id in db.solved_ids(),
            score=db.total_score(),
        )

    @app.route("/api/submit", methods=["POST"])
    def submit():
        data = request.get_json(silent=True) or {}
        challenge_id = data.get("challenge_id")
        flag = data.get("flag")
        if not challenge_id or db.get_challenge(challenge_id) is None:
            return jsonify({"result": "Wrong"}), 404
        result = verify(challenge_id, flag)
        meta = app.challenges.get(challenge_id) or {}
        if result == "Correct" and meta.get("kind") == "linux":
            threading.Thread(
                target=_auto_reset,
                args=(app, challenge_id),
                daemon=True,
            ).start()
        return jsonify({"result": result})

    @app.route("/api/status/<challenge_id>")
    def status(challenge_id):
        return jsonify({"solved": challenge_id in db.solved_ids()})

    @app.route("/api/reset/<challenge_id>", methods=["POST"])
    def reset(challenge_id):
        c = db.get_challenge(challenge_id)
        if c is None or c["kind"] != "linux":
            return jsonify({"ok": False, "error": "not found"}), 404
        meta = app.challenges.get(challenge_id) or {}
        ok = reset_challenge(
            meta,
            app.config["SSH_RESET_PRIVATE_KEY"],
            app.config["RESET_TIMEOUT"],
        )
        return (
            jsonify({"ok": ok, "error": "" if ok else "reset failed"}),
            200 if ok else 502,
        )

    return app


def _auto_reset(app, challenge_id):
    """A solved Linux challenge is reset so the box is fresh for the next player."""
    meta = app.challenges.get(challenge_id) or {}
    ok = reset_challenge(
        meta,
        app.config["SSH_RESET_PRIVATE_KEY"],
        app.config["RESET_TIMEOUT"],
    )
    if not ok:
        log.warning("auto-reset after solve failed for %s", challenge_id)


application = create_app()

if __name__ == "__main__":
    application.run(host="0.0.0.0", port=8080, threaded=True)
