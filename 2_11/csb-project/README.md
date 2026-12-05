# MyNotes — Cyber Security Base Course Project

A simple personal notes web app built with Python and Django for the
mandatory course project of **Cyber Security Base: Introduction to
Cyber Security (MOOC, University of Helsinki)**.

Users can register, log in, write notes (title, content and an
optional private code), view their own notes and search notes by
title. The app deliberately contains **five security flaws**, all
from the **OWASP Top Ten 2021** list. Each flaw is marked in the code
with a `FLAW` comment, and its fix is written right next to it as a
commented-out `FIX` block. There are no separate branches or versions
— the flawed code and the fix live in the same files.

## The five flaws (OWASP Top Ten 2021)

| # | Flaw | Category | Where | Screenshot |
|---|------|----------|-------|------------|
| 1 | Any logged-in user can open any other user's note by changing the id in the URL | A01:2021 Broken Access Control | `notes/views.py` — `note_detail` | `screenshots/flaw-1-before-1.png` / `flaw-1-after-1.png` |
| 2 | A note's private code is stored in plaintext in the database | A02:2021 Cryptographic Failures | `notes/models.py` — `Note.secret` / `save()` | `screenshots/flaw-2-before-1.png` / `flaw-2-after-1.png` |
| 3 | The search box builds raw SQL with string formatting, so `' OR '1'='1` lists every note in the database | A03:2021 Injection | `notes/views.py` — `search` | `screenshots/flaw-3-before-1.png` / `flaw-3-after-1.png` |
| 4 | Any password is accepted (even a 1-character password) and failed logins are never limited | A07:2021 Identification and Authentication Failures | `notes/views.py` — `register` / `login_view` | `screenshots/flaw-4-before-1.png` / `flaw-4-after-1.png` |
| 5 | Failed login attempts are never logged anywhere | A09:2021 Security Logging and Monitoring Failures | `notes/views.py` — `login_view`, `csbproject/settings.py` (LOGGING) | `screenshots/flaw-5-before-1.png` / `flaw-5-after-1.png` |

The screenshots in `screenshots/` show each flaw **before** the fix
and **after** the fix. They are screenshots of the running app in a
web browser, or of the server terminal — never screenshots of code.

## How to run it

You need **Python 3.10 or newer**. No database server is needed
(the app uses SQLite).

### Linux

```bash
git clone https://github.com/haseeb721/csb-project.git
cd csb-project
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/ in your browser.

### macOS

```bash
git clone https://github.com/haseeb721/csb-project.git
cd csb-project
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/ in your browser.

### Windows

```bat
git clone https://github.com/haseeb721/csb-project.git
cd csb-project
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```

Then open http://127.0.0.1:8000/ in your browser.

## Demo accounts

Create two accounts in the browser (Register page) — for example
`alice` and `bob` — and write a note as each of them. Then:

1. **Flaw 1:** log in as alice and open `/notes/<id of one of bob's
   notes>/` — bob's note is shown. After the fix the same URL shows
   "Note not found".
2. **Flaw 2:** write a note with a private code, then run
   `sqlite3 db.sqlite3 "SELECT title, secret FROM notes_note;"` — the
   code is stored in clear text. After the fix it is stored as a
   `pbkdf2_sha256` hash.
3. **Flaw 3:** search for `' OR '1'='1` — every note in the database
   is listed, including other users' notes. After the fix the search
   returns "No notes found".
4. **Flaw 4:** register a new account with the password `a` — the
   account is created. After the fix the form answers "This password
   is too short. It must contain at least 8 characters."
5. **Flaw 5:** log in with a wrong password several times, then run
   `ls logs/` — there is no log file at all. After the fix the file
   `logs/security.log` contains one WARNING line per failed attempt.

## How to apply the fixes

Every fix is written as a commented-out block directly below the
flawed code, marked with `# FIX-START <name>` / `# FIX-END <name>`.
Uncomment a block to apply that fix. The "after" screenshots were
made by uncommenting all five fix blocks (and, for flaw 3, commenting
out the vulnerable query, which is marked `# FLAW-START` /
`# FLAW-END`), then running the app again with a fresh database.
