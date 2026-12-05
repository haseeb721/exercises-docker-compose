#!/usr/bin/env python3
"""Take browser screenshots of the MyNotes app for the CSB project.

Runs on the server, from the project directory that is being served:

    /data/dev/csb-venv/bin/python screenshots.py --phase before --port 8000 --db db.sqlite3 --out screenshots
    /data/dev/csb-venv/bin/python screenshots.py --phase after  --port 8001 --db db.sqlite3 --out screenshots

Reads note ids from the SQLite database. Requires Chrome +
ChromeDriver (already on the server).
"""
import argparse
import sqlite3
import sys
import time
import urllib.parse

from selenium import webdriver


def note_id(db, title):
    conn = sqlite3.connect(db)
    row = conn.execute(
        "SELECT id FROM notes_note WHERE title = ?", (title,)
    ).fetchone()
    conn.close()
    if row is None:
        raise SystemExit(f"note not found in db: {title!r}")
    return row[0]


def make_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,900")
    driver = webdriver.Chrome(
        executable_path="/usr/local/bin/chromedriver", options=options
    )
    driver.implicitly_wait(5)
    return driver


def login(driver, base, username, password):
    driver.get(base + "/login/")
    driver.find_element_by_id("id_username").send_keys(username)
    driver.find_element_by_id("id_password").send_keys(password)
    driver.find_element_by_css_selector("button[type=submit]").click()
    time.sleep(1)


def shot(driver, path):
    time.sleep(1)
    driver.save_screenshot(path)
    print("saved", path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=["before", "after"], required=True)
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--db", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    base = f"http://127.0.0.1:{args.port}"
    driver = make_driver()
    try:
        login(driver, base, "alice", "alicepass123")
        assert "Logged in as" in driver.page_source and "Log out" in driver.page_source, "login failed"

        bob_note = note_id(args.db, "Bob's secret plan")
        alice_note = note_id(args.db, "Shopping list")

        # Flaw 1: alice opens bob's note.
        driver.get(f"{base}/notes/{bob_note}/")
        shot(driver, f"{args.out}/flaw-1-{args.phase}-1.png")

        # Flaw 2: the note detail page shows the private code.
        if args.phase == "before":
            driver.get(f"{base}/notes/{alice_note}/")
        else:
            # After the fix: create a NEW note, its secret is hashed.
            driver.get(f"{base}/notes/new/")
            driver.find_element_by_id("id_title").send_keys("New secret note")
            driver.find_element_by_id("id_content").send_keys(
                "A brand new note, written after the fix."
            )
            driver.find_element_by_id("id_secret").send_keys("NEW-SECRET-99")
            driver.find_element_by_css_selector("button[type=submit]").click()
            time.sleep(1)
        shot(driver, f"{args.out}/flaw-2-{args.phase}-1.png")

        # Flaw 3: SQL injection in the search box.
        q = urllib.parse.quote("' OR '1'='1")
        driver.get(f"{base}/search/?q={q}")
        shot(driver, f"{args.out}/flaw-3-{args.phase}-1.png")

        # Flaw 4: register with a 1-character password.
        driver.get(f"{base}/register/")
        username = "mallory" if args.phase == "before" else "mallory2"
        driver.find_element_by_id("id_username").send_keys(username)
        driver.find_element_by_id("id_password1").send_keys("a")
        driver.find_element_by_id("id_password2").send_keys("a")
        driver.find_element_by_css_selector("button[type=submit]").click()
        shot(driver, f"{args.out}/flaw-4-{args.phase}-1.png")
    finally:
        driver.quit()
    print("DONE", args.phase)


if __name__ == "__main__":
    main()
