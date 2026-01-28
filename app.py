from flask import Flask, render_template, session, redirect
from config import Config
from extensions import db
from auth_routes import auth_bp
from notes_routes import notes_bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(auth_bp)
app.register_blueprint(notes_bp)

with app.app_context():
    db.create_all()

from flask import make_response

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect("/")

    response = make_response(
        render_template("dashboard.html", name=session["user_name"])
    )
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"

    return response


if __name__ == "__main__":
    app.run(debug=True)
