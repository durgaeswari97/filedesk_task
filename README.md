# FileDesk
Flask + MySQL app: sign-up, login, dashboard, file upload and download.

## Local setup
1. `python -m venv venv`, then `source venv/bin/activate` (Windows: `venv\Scripts\activate`)
2. `pip install -r requirements.txt`
3. `mysql -u root -p -e "CREATE DATABASE webapp"`
4. `mysql -u root -p webapp -e "source schema.sql"`
5. Copy `.env.example` to `.env` and fill it in.
6. `python app.py`, then open http://127.0.0.1:5000

## Hosting (Render + Aiven MySQL)
1. Create a MySQL service on Aiven. Run `schema.sql` on it and download its CA certificate.
2. On Render, create a Web Service from this repository.
   - Build: `pip install -r requirements.txt`
   - Start: `gunicorn app:app`
3. Add the variables from `.env.example`, with `COOKIE_SECURE=1`.
4. Add the certificate as a secret file `ca.pem` and set `DB_SSL_CA=/etc/secrets/ca.pem`.

Deployed link: _add yours here_

## Assumptions
- Email is the login ID and is unique.
- At least one of the two upload fields must be filled. Total limit is 5 MB.
- The test download is a generated text file.
- Filenames use the logged-in name plus a random suffix to prevent overwrites.
- On a host with temporary disk (such as Render's free tier), uploaded files are lost
  on restart or redeploy, while their database records remain.
