"""Application entry point."""
import os

from flask import Flask, flash, redirect, render_template, url_for
from flask_wtf.csrf import CSRFError, CSRFProtect

import auth
import files
from config import Config
from db import close_db


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    os.makedirs(app.config["UPLOAD_DIR"], exist_ok=True)
    CSRFProtect(app)
    app.register_blueprint(auth.bp)
    app.register_blueprint(files.bp)
    app.teardown_appcontext(close_db)

    @app.get("/")
    def home():
        return redirect(url_for("files.dashboard"))

    @app.errorhandler(413)
    def too_large(_e):
        flash("Upload is too large. The limit is 5 MB in total.", "error")
        return redirect(url_for("files.dashboard"))

    @app.errorhandler(CSRFError)
    def expired(_e):
        flash("The form expired. Please try again.", "error")
        return redirect(url_for("auth.login"))

    @app.errorhandler(500)
    def server_error(_e):
        return render_template("error.html"), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run()
