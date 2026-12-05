from django.contrib.auth.models import User
from django.db import models

# FIX-START flaw-2
# from django.contrib.auth.hashers import make_password
# FIX-END flaw-2


class Note(models.Model):
    """A personal note belonging to one user.

    Each note has a title, free text, and a 'secret' — a private code
    the user wants to keep with the note (for example a PIN or a
    password hint).
    """

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notes")
    title = models.CharField(max_length=200)
    content = models.TextField()
    secret = models.CharField(
        max_length=200,
        blank=True,
        help_text="A private code for this note (for example a PIN).",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    # ------------------------------------------------------------------
    # FLAW 2 — A02:2021 Cryptographic Failures
    # The 'secret' field is stored in PLAINTEXT in the database. Anyone
    # who can read the database file, a backup, or the result of an SQL
    # injection can read every user's secret. Sensitive data must never
    # be stored in plaintext.
    #
    # How to see it: create a note with a secret, then run
    #   sqlite3 db.sqlite3 "SELECT title, secret FROM notes_note;"
    # and the secret is printed in clear text. The note detail page
    # also shows the secret as it was typed.
    # ------------------------------------------------------------------
    # FIX-START flaw-2-save
    # def save(self, *args, **kwargs):
    #     # Hash the secret before it reaches the database, the same way
    #     # Django hashes user passwords. A stored hash cannot be turned
    #     # back into the original secret.
    #     if self.secret and not self.secret.startswith("pbkdf2_"):
    #         self.secret = make_password(self.secret)
    #     super().save(*args, **kwargs)
    # FIX-END flaw-2-save
