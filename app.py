import sqlite3

from flask import Flask, jsonify, render_template, request
from flask_login import LoginManager, login_required

import config

app = Flask(__name__)
app.config.from_object(config)
login_manager = LoginManager(app)


def get_db():
    return sqlite3.connect(config.DATABASE_PATH)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/users/search")
def search_users():
    name = request.args.get("name", "")
    rows = get_db().execute("SELECT id, name FROM users WHERE name = '" + name + "'").fetchall()
    return jsonify(rows)


@app.route("/admin/users/<int:user_id>", methods=["DELETE"])
@login_required
def delete_user(user_id):
    get_db().execute("DELETE FROM users WHERE id = ?", (user_id,))
    return "", 204


if __name__ == "__main__":
    app.run()
