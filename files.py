"""Dashboard, file upload and test file download."""
import io
import os
import uuid

from flask import (Blueprint, current_app, flash, redirect, render_template,
                   request, send_file, session, url_for)
from werkzeug.utils import secure_filename

from auth import login_required
from db import query

bp = Blueprint("files", __name__)

# extension -> (required leading bytes, MIME type)
ALLOWED = {
    "pdf": (b"%PDF-", "application/pdf"),
    "png": (b"\x89PNG\r\n\x1a\n", "image/png"),
    "jpg": (b"\xff\xd8\xff", "image/jpeg"),
    "jpeg": (b"\xff\xd8\xff", "image/jpeg"),
}


def check_file(file):
    """Return (extension, mime) if name and content agree, else None."""
    ext = file.filename.rsplit(".", 1)[-1].lower()
    if "." not in file.filename or ext not in ALLOWED:
        return None
    signature, mime = ALLOWED[ext]
    head = file.stream.read(len(signature))
    file.stream.seek(0)
    return (ext, mime) if head == signature else None


@bp.get("/dashboard")
@login_required
def dashboard():
    uploads = query("SELECT filename, file_type, uploaded_at FROM files"
                    " WHERE user_id = %s ORDER BY id DESC", (session["user_id"],))
    return render_template("dashboard.html", uploads=uploads)


@bp.post("/upload")
@login_required
def upload():
    chosen = [f for f in (request.files.get("file1"), request.files.get("file2"))
              if f and f.filename]
    checked = [(f, check_file(f)) for f in chosen]
    if not chosen:
        flash("Choose at least one file.", "error")
    elif not all(info for _, info in checked):
        # Validate everything before saving anything
        flash("Only real PDF, PNG or JPEG files are allowed.", "error")
    else:
        owner = secure_filename(session["name"]) or f"user{session['user_id']}"
        for file, (ext, mime) in checked:
            stored = f"{owner[:50]}_{uuid.uuid4().hex[:8]}.{ext}"
            path = os.path.join(current_app.config["UPLOAD_DIR"], stored)
            file.save(path)
            try:
                query("INSERT INTO files (user_id, filename, file_type) VALUES (%s, %s, %s)",
                      (session["user_id"], stored, mime))
            except Exception:
                os.remove(path)  # no orphan files if the database write fails
                raise
        flash(f"Uploaded {len(checked)} file(s).", "success")
    return redirect(url_for("files.dashboard"))


@bp.get("/download")
@login_required
def download():
    content = f"Test file generated for {session['name']}.\n".encode()
    return send_file(io.BytesIO(content), as_attachment=True,
                     download_name="test-file.txt", mimetype="text/plain")
