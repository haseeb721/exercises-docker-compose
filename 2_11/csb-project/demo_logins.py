#!/usr/bin/env python3
"""Attempt failed logins against the running app and print the result.

Used to demonstrate flaw 5 (no security logging): several wrong
passwords in a row, then check whether any log file exists.

Usage:
    python3 demo_logins.py <base_url> <username> <wrong_password> <count>
"""
import re
import sys

import requests

base, username, password, count = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
session = requests.Session()
for i in range(1, count + 1):
    page = session.get(base + "/login/")
    token = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', page.text).group(1)
    resp = session.post(
        base + "/login/",
        data={"csrfmiddlewaretoken": token, "username": username, "password": password},
        allow_redirects=False,
    )
    failed = "Invalid username or password." in resp.text
    print(f"attempt {i}: POST /login/ username={username!r} -> HTTP {resp.status_code} "
          f"({'login rejected' if failed else 'unexpected response'})")
print(f"{count} failed login attempts finished")
