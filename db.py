"""One MySQL connection per request, with parameterised queries."""
import pymysql
from flask import current_app, g


def get_db():
    if "db" not in g:
            options = dict(current_app.config["DB"], autocommit=True,
                      cursorclass=pymysql.cursors.DictCursor,
                      init_command="SET time_zone = '+05:30'")
        if current_app.config["DB_SSL_CA"]:
            options["ssl"] = {"ca": current_app.config["DB_SSL_CA"]}
        g.db = pymysql.connect(**options)
    return g.db


def query(sql, params=()):
    """Run a statement and return all rows."""
    with get_db().cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchall()


def close_db(_error=None):
    if "db" in g:
        g.pop("db").close()
