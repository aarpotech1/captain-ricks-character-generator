"""CAPTAIN RICK'S CHARACTER GENERATOR — the house installer.

Copies the program from this folder into the owner's chosen home
(default: ~/CaptainRicksCharacterGenerator, or the folder named on
the command line), verifies every copied file's SHA-256 against its
source, and writes the install record (.generator-manifest.json +
INSTALL-REPORT.txt) into the installed copy. The uninstaller reads
that same record and removes exactly what the installer placed —
nothing else.

Run:  python3 install.py [target-folder]
"""

import hashlib
import json
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP_DIRS = {"__pycache__", "updates"}
SKIP_FILES = {"roster.json"}


def sha256_path(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def collect():
    out = []
    for root, dirs, files in os.walk(HERE):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name in SKIP_FILES or name == ".generator-manifest.json":
                continue
            out.append(os.path.relpath(os.path.join(root, name), HERE))
    return sorted(out)


def main(argv):
    target = argv[0] if argv else os.path.expanduser("~/CaptainRicksCharacterGenerator")
    files = collect()
    os.makedirs(target, exist_ok=True)
    placed = []
    for rel in files:
        src = os.path.join(HERE, rel)
        dst = os.path.join(target, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        ok = sha256_path(src) == sha256_path(dst)
        placed.append({"file": rel, "sha256": sha256_path(dst), "verified": ok})
    manifest = {"program": "captain-ricks-character-generator",
                "installed_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                "files": placed}
    with open(os.path.join(target, ".generator-manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=1)
    bad = [p["file"] for p in placed if not p["verified"]]
    with open(os.path.join(target, "INSTALL-REPORT.txt"), "w") as fh:
        fh.write("CAPTAIN RICK'S CHARACTER GENERATOR — install report\n")
        fh.write(f"Installed to: {target}\nFiles placed: {len(placed)}\n")
        fh.write(f"Checksum failures: {len(bad)}\n")
        for p in placed:
            fh.write(f"  {'OK ' if p['verified'] else 'BAD'} {p['file']}\n")
    print(f"Installed {len(placed)} files to {target}; checksum failures: {len(bad)}")
    print("Run it:  python3 character_generator.py")
    print("Panel:   character-generator-panel.html")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
