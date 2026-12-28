"""Sign-up, login and logout."""
import re
from functools import wraps

import pymysql
from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from db import query

bp = Blueprint("auth", __name__)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Log in to continue.", "error")
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)
    return wrapped


def validate_signup(f):
    """Return a list of error messages (empty when the input is valid)."""
    rules = [
        (2 <= len(f["name"]) <= 100, "Name must be 2 to 100 characters."),
        (re.fullmatch(r"[0-9]{1,3}", f["age"]) and 1 <= int(f["age"]) <= 120,
         "Age must be between 1 and 120."),
        (5 <= len(f["address"]) <= 255, "Address must be 5 to 255 characters."),
        (len(f["email"]) <= 150 and re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", f["email"]),
         "Enter a valid email address."),
        (re.fullmatch(r"\+?[0-9]{10,15}", f["mobile"]), "Mobile must be 10 to 15 digits."),
        (re.fullmatch(r"(?=.*[A-Za-z])(?=.*\d).{8,128}", f["password"]),
         "Password needs 8+ characters with a letter and a number."),
    ]
    return [message for ok, message in rules if not ok]


@bp.route("/signup", methods=["GET", "POST"])
def signup():
    form = {}
    if request.method == "POST":
        keys = ("name", "age", "address", "email", "mobile", "password")
        form = {k: request.form.get(k, "") for k in keys}
        form.update({k: form[k].strip() for k in keys if k != "password"})
        form["email"] = form["email"].lower()
        errors = validate_signup(form)
        if not errors:
            try:
                query("INSERT INTO users (name, age, address, email, mobile, password_hash)"
                      " VALUES (%s, %s, %s, %s, %s, %s)",
                      (form["name"], int(form["age"]), form["address"], form["email"],
                       form["mobile"], generate_password_hash(form["password"])))
                flash("Account created. Log in to continue.", "success")
                return redirect(url_for("auth.login"))
            except pymysql.err.IntegrityError:
                errors = ["That email is already registered."]
        for message in errors:
            flash(message, "error")
    return render_template("signup.html", form=form)


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        rows = query("SELECT id, name, password_hash FROM users WHERE email = %s", (email,))
        if rows and check_password_hash(rows[0]["password_hash"],
                                        request.form.get("password", "")):
            session.clear()
            session.update(user_id=rows[0]["id"], name=rows[0]["name"])
            return redirect(url_for("files.dashboard"))
        flash("Email or password is incorrect.", "error")
    return render_template("login.html")


@bp.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
