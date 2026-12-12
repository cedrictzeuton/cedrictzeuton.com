#!/usr/bin/env python3
"""Set (or change) the /admin password for cedrictzeuton.com.

Prompts for a password without echoing it, then writes only a random salt and a
PBKDF2-SHA256 hash into admin/index.html. The password itself is never stored.

Usage (from the repo root):  python3 tools/set_admin_password.py
"""
import getpass, hashlib, os, re, sys
from pathlib import Path

ITERATIONS = 310000  # must match ITERATIONS in admin/index.html
ADMIN_PAGE = Path(__file__).resolve().parent.parent / "admin" / "index.html"

pw = getpass.getpass("New admin password: ")
if len(pw) < 10:
    sys.exit("Please use at least 10 characters (a short passphrase is ideal).")
if getpass.getpass("Repeat password: ") != pw:
    sys.exit("Passwords did not match. Nothing changed.")

salt = os.urandom(16)
digest = hashlib.pbkdf2_hmac("sha256", pw.encode("utf-8"), salt, ITERATIONS).hex()

html = ADMIN_PAGE.read_text(encoding="utf-8")
html, n1 = re.subn(r'const ADMIN_SALT = "[0-9a-f]*";', f'const ADMIN_SALT = "{salt.hex()}";', html)
html, n2 = re.subn(r'const ADMIN_HASH = "[0-9a-f]*";', f'const ADMIN_HASH = "{digest}";', html)
if n1 != 1 or n2 != 1:
    sys.exit("Could not find ADMIN_SALT / ADMIN_HASH in admin/index.html. Nothing changed.")
ADMIN_PAGE.write_text(html, encoding="utf-8")
print("Admin password set. Commit and push admin/index.html to apply it.")
