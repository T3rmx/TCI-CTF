from flask import Flask, abort, jsonify, render_template, request
from flask_sock import Sock

from . import config
from . import db
from .challenges import CHALLENGES
from .flagchecker import verify
from .terminal import register_terminal


def create_app():
    app = Flask(__name__)
    app.config.from_object(config.Config)
    app.challenges = CHALLENGES

    db.init_db(app)

    sock = Sock(app)
    register_terminal(sock, app)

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
        return jsonify({"result": result})

    @app.route("/api/status/<challenge_id>")
    def status(challenge_id):
        return jsonify({"solved": challenge_id in db.solved_ids()})

    return app


application = create_app()

if __name__ == "__main__":
    application.run(host="0.0.0.0", port=8080, threaded=True)
