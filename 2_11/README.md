# Exercise 2.11: my own project in containers

I picked MyNotes, the Django app I built for the Cyber Security Base
course project. It lives at github.com/haseeb721/csb-project and a copy
of the code is in csb-project/ here so this folder builds on its own.
The app is a small notes app with login, plain Django and SQLite, no
extra services needed.

Before this, the app only ran from a virtualenv on the server. Now it
runs in a container, and the setup is the same on any machine with
Docker. The Dockerfile installs the requirements and starts the dev
server. The compose file mounts the code back into the container, so
edits on the host show up right away through the dev server reloader,
and the SQLite file stays on the host too.

How to run it:

```console
docker compose up -d --build
docker compose exec web python manage.py migrate
```

Then open http://localhost:8000. The first time, create a user with
`docker compose exec web python manage.py createsuperuser`, or load the
demo data with `docker compose exec web python manage.py shell < seed.py`.

To stop it: `docker compose down`.
