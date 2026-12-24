"""CAPTAIN RICK'S CHARACTER GENERATOR — the house uninstaller.

Reads the install record (.generator-manifest.json in the installed
copy) and removes exactly the files the installer placed — nothing
else. Your saved roster (roster.json) and any update packages are
yours and are left alone unless you delete them yourself.

Run:  python3 uninstall.py
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MANIFEST = os.path.join(HERE, ".generator-manifest.json")


def main():
    if not os.path.exists(MANIFEST):
        print("No install record here (.generator-manifest.json) — nothing removed.")
        return 1
    with open(MANIFEST) as fh:
        manifest = json.load(fh)
    removed = 0
    for entry in manifest.get("files", []):
        path = os.path.join(HERE, entry["file"])
        if os.path.exists(path):
            os.remove(path)
            removed += 1
    os.remove(MANIFEST)
    print(f"Removed {removed} installed files. Your roster.json was left alone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
