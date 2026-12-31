"""Adds or replaces the support email on every page that needs one."""
import re
import sys
from pathlib import Path

if len(sys.argv) != 2 or not re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", sys.argv[1]):
    sys.exit("Usage: python3 set_email.py name@example.com")
link = f'<a href="mailto:{sys.argv[1]}">{sys.argv[1]}</a>'
for name in ("support.html", "privacy.html", "terms.html"):
    page = Path(__file__).with_name(name)
    text, count = re.subn(
        r"<!-- email -->.*?<!-- /email -->",
        lambda _: f"<!-- email --><p>Email {link}.</p><!-- /email -->",
        page.read_text(encoding="utf-8"), flags=re.S)
    if count != 1:
        sys.exit(f"{name} is missing its email marker, so nothing was changed there.")
    page.write_text(text, encoding="utf-8")
    print(f"Updated {name}")
