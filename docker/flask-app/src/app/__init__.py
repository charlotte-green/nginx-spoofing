from flask import Flask, request

app = Flask(__name__)


@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def index(path):
    xff = request.headers.get("X-Forwarded-For", "")

    return {
        "x_forwarded_for": xff,
    }
