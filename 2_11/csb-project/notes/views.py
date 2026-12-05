import logging

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404, redirect, render

from .models import Note

logger = logging.getLogger("security")


def register(request):
    """Create a new user account."""
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password1 = request.POST.get("password1", "")
        password2 = request.POST.get("password2", "")
        if not username:
            messages.error(request, "Please enter a username.")
        elif password1 != password2:
            messages.error(request, "The two passwords do not match.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "That username is already taken.")
        else:
            # ----------------------------------------------------------
            # FLAW 4 — A07:2021 Identification and Authentication
            # Failures (part 1: weak passwords)
            # The password is never validated. A 1-character password
            # such as "a" is accepted, and Django's password validators
            # (configured in csbproject/settings.py) are never called.
            # There is also no limit on failed login attempts, so an
            # attacker can guess passwords forever (see login_view).
            #
            # How to see it: register a new account with the password
            # "a" — the account is created and the password works.
            # ----------------------------------------------------------
            # FIX-START flaw-4
            # try:
            #     validate_password(password1)
            # except ValidationError as exc:
            #     for error in exc.messages:
            #         messages.error(request, error)
            #     return render(request, "notes/register.html")
            # FIX-END flaw-4
            user = User.objects.create_user(username=username, password=password1)
            login(request, user)
            messages.success(request, "Account created. Welcome, %s!" % username)
            return redirect("note_list")
    return render(request, "notes/register.html")


def login_view(request):
    """Log a user in."""
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("note_list")
        # --------------------------------------------------------------
        # FLAW 5 — A09:2021 Security Logging and Monitoring Failures
        # A failed login attempt is never logged anywhere. There is no
        # security log file and no alert, so a brute-force attack
        # (thousands of wrong passwords) would go completely unnoticed.
        #
        # How to see it: try to log in with a wrong password several
        # times, then check for a log file — there is none:
        #   ls logs/        -> No such file or directory
        # --------------------------------------------------------------
        # FIX-START flaw-5
        # logger.warning("Failed login attempt for username '%s' from %s",
        #                username, request.META.get("REMOTE_ADDR"))
        # FIX-END flaw-5
        messages.error(request, "Invalid username or password.")
    return render(request, "notes/login.html")


def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("login")


@login_required
def note_list(request):
    """Show the logged-in user's own notes."""
    notes = Note.objects.filter(owner=request.user).order_by("-created_at")
    return render(request, "notes/note_list.html", {"notes": notes})


@login_required
def note_detail(request, pk):
    """Show one note."""
    note = get_object_or_404(Note, pk=pk)
    # --------------------------------------------------------------
    # FLAW 1 — A01:2021 Broken Access Control
    # The note is fetched by its id from the URL, but the view never
    # checks that the note belongs to the logged-in user. Any logged-in
    # user can read ANY other user's note by changing the number in
    # the URL, e.g. /notes/3/ shows user bob's note to user alice.
    #
    # How to see it: log in as alice, then open /notes/<id of one of
    # bob's notes>/ — bob's private note is displayed.
    # --------------------------------------------------------------
    # FIX-START flaw-1
    # if note.owner != request.user:
    #     return render(request, "notes/not_found.html", status=404)
    # FIX-END flaw-1
    return render(request, "notes/note_detail.html", {"note": note})


@login_required
def note_create(request):
    """Create a new note."""
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        content = request.POST.get("content", "")
        secret = request.POST.get("secret", "")
        if not title:
            messages.error(request, "Please enter a title.")
        else:
            note = Note.objects.create(
                owner=request.user, title=title, content=content, secret=secret
            )
            return redirect("note_detail", pk=note.pk)
    return render(request, "notes/note_form.html")


@login_required
def search(request):
    """Search notes by title."""
    q = request.GET.get("q", "")
    notes = []
    if q:
        # ----------------------------------------------------------
        # FLAW 3 — A03:2021 Injection (SQL injection)
        # The search term is pasted directly into a raw SQL query with
        # string formatting. Searching for
        #   ' OR '1'='1
        # returns EVERY note in the database, including notes that
        # belong to other users.
        #
        # How to see it: search for ' OR '1'='1 — the results page
        # lists all notes from all users.
        # ----------------------------------------------------------
        # FLAW-START flaw-3
        notes = Note.objects.raw(
            "SELECT * FROM notes_note WHERE title LIKE '%%%s%%'" % q
        )
        # FLAW-END flaw-3
        # FIX-START flaw-3
        # notes = Note.objects.raw(
        #     "SELECT * FROM notes_note WHERE title LIKE %s", ["%" + q + "%"])
        # FIX-END flaw-3
    return render(request, "notes/search.html", {"notes": notes, "q": q})
