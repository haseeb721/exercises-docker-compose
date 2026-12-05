"""Seed demo data for the MyNotes CSB project.

Creates two users (alice / bob) with two notes each, and prints the
note ids. Run from the project directory:

    python manage.py shell < seed.py

WARNING: demo data only — the passwords below are public test
accounts for the course project, not real credentials.
"""
import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "csbproject.settings")
django.setup()

from django.contrib.auth.models import User  # noqa: E402

from notes.models import Note  # noqa: E402

Note.objects.all().delete()
User.objects.filter(username__in=["alice", "bob"]).delete()

alice = User.objects.create_user(username="alice", password="alicepass123")
bob = User.objects.create_user(username="bob", password="bobpass123")

notes = [
    Note.objects.create(
        owner=alice,
        title="Shopping list",
        content="Milk, bread, eggs, coffee.",
        secret="ALICE-SECRET-7",
    ),
    Note.objects.create(
        owner=alice,
        title="Todo for the week",
        content="Finish the report, call the bank.",
        secret="TODO-123",
    ),
    Note.objects.create(
        owner=bob,
        title="Bob's secret plan",
        content="Surprise party for Alice on Friday. Do not tell her.",
        secret="BOB-SECRET-42",
    ),
    Note.objects.create(
        owner=bob,
        title="Bob's diary",
        content="Today I learned Django. It was easier than I thought.",
        secret="DIARY-9",
    ),
]

for note in notes:
    print(f"note {note.pk}: {note.owner.username} / {note.title!r} / secret={note.secret!r}")
print("seeded: alice/alicepass123, bob/bobpass123")
