# FileDesk

A full-stack web app built with Flask and MySQL, with an HTML, CSS and JavaScript frontend.

**Live application:** https://filedesktask-production.up.railway.app

## Features
- Sign-up with name, age, address, email, mobile number and password
- Login and logout
- Test file download
- Upload of up to two PDF, PNG or JPEG files
- Upload details (filename, type, time and user) stored in MySQL

## Security
- Passwords are stored as salted hashes
- Parameterised SQL queries
- CSRF protection on all forms
- Server-side input validation
- File type checked by both extension and file signature
- 5 MB upload limit

## Project structure
```
app.py          Application setup and error handling
auth.py         Sign-up, login and logout
files.py        Dashboard, upload and download
db.py           MySQL connection and queries
config.py       Settings from environment variables
schema.sql      Database tables
templates/      HTML pages
static/         CSS and JavaScript
```

## Local setup
Requirements: Python 3.10+ and MySQL Server.

1. Clone the repository and open its folder.
2. Create and activate a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate          # Windows
   source .venv/bin/activate       # macOS or Linux
   ```
3. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```

## Database setup
1. Log in with `mysql -u root -p`, then run:
   ```sql
   CREATE DATABASE webapp;
   USE webapp;
   source schema.sql
   ```
2. Copy `.env.example` to `.env`, then set `SECRET_KEY` and `DB_PASSWORD`.

## Run
```
python app.py
```
Open http://127.0.0.1:5000/signup

## Hosting (Railway)
- The app is deployed from GitHub with the start command
  `gunicorn app:app --bind 0.0.0.0:8080`
- The database is Railway MySQL, with tables created from `schema.sql`
- Variables: `SECRET_KEY`, `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`,
  `DB_NAME`, `UPLOAD_DIR`, `COOKIE_SECURE=1`, `PORT=8080`

## Assumptions
- Email is the login ID and must be unique.
- At least one of the two upload fields must be filled.
- The test download is a generated text file.
- Filenames use the user's name plus a random suffix to prevent overwrites.
- Uploaded files persist across redeploys only if a volume is attached at
  - Uploaded files are stored on a Railway volume mounted at /data.