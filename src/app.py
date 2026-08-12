import os

from flask import Flask, abort, jsonify, request, send_file


def create_app(config: dict = None) -> Flask:
    app = Flask(__name__)
    if config:
        app.config.update(config)

    @app.route("/")
    def index():
        return jsonify({"message": "Hello from Flask app"})

    @app.route("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.route("/add")
    def add():
        a = request.args.get("a")
        b = request.args.get("b")
        try:
            a_val = float(a)
            b_val = float(b)
        except (TypeError, ValueError):
            return jsonify({"error": "invalid parameters"}), 400
        return jsonify({"result": a_val + b_val})

    @app.route("/openapi")
    def openapi():
        path = os.path.join(os.getcwd(), "docs", "openapi.json")
        if os.path.exists(path):
            return send_file(path, mimetype="application/json")
        abort(404)

    @app.route("/multiply")
    def multiply():
        a = request.args.get("a")
        b = request.args.get("b")
        try:
            a_val = float(a)
            b_val = float(b)
        except (TypeError, ValueError):
            return jsonify({"error": "invalid parameters"}), 400
        return jsonify({"result": a_val * b_val})

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000)
