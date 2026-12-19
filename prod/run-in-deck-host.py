#!/usr/bin/env python3
"""DeskWorld -> Deck Host.

Opens the DeskWorld desk server (port 43167 by default) in a Deck Host window.

Finding the Deck Host (first match wins):
  1. the DESKWORLD_DECK_HOST environment variable (full path to deck_host.py)
  2. this ROM dropped into ROM DECK's roms/ folder:  <ROM DECK>/shell/deck_host.py
  3. this ROM cloned next to ROM DECK:  ../rom-deck-surface/shell/deck_host.py

No Deck Host? Run run-desktop-browser.bat (or python prod/run-standalone.py) and open
http://127.0.0.1:43167/ in any browser instead.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True

PROD = Path(__file__).resolve().parent
ROM = PROD.parent
SYS = PROD / "desk_sys"
PORT = os.environ.get("POCKET_DESKTOP_PORT", "43167")
URL = f"http://127.0.0.1:{PORT}/"
HEALTH = f"http://127.0.0.1:{PORT}/api/health"


def _ancestors(path: Path, depth: int = 4) -> list[Path]:
    out = [path]
    for _ in range(depth):
        if out[-1].parent == out[-1]:
            break
        out.append(out[-1].parent)
    return out


def find_deck_host() -> Path | None:
    env = os.environ.get("DESKWORLD_DECK_HOST", "").strip()
    if env:
        p = Path(env).expanduser()
        return p if p.is_file() else None
    candidates: list[Path] = []
    for base in _ancestors(ROM):
        candidates.append(base / "shell" / "deck_host.py")
        for name in ("rom-deck-surface", "ROM_DECK"):
            candidates.append(base / name / "shell" / "deck_host.py")
    for c in candidates:
        if c.is_file():
            return c
    return None


def main() -> int:
    if not (SYS / "server.py").is_file():
        print("DeskWorld: server missing", file=sys.stderr)
        return 1
    deck = find_deck_host()
    if deck is None:
        print(
            "DeskWorld could not find the Deck Host window runtime (shell/deck_host.py).\n\n"
            "Put this folder inside ROM DECK's roms/ folder, clone ROM DECK next to it,\n\n"
            "or set DESKWORLD_DECK_HOST to the full path of deck_host.py.\n\n"
            "Or run it in a browser: prod/run-desktop-browser.bat -> http://127.0.0.1:%s/" % PORT,
            file=sys.stderr,
        )
        return 1
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env.setdefault("DESK_HOST", "127.0.0.1")
    env.setdefault("DECK_HOST_WINDOW_MODE", "maximized")
    cmd = [
        sys.executable,
        str(deck),
        "--title",
        "DeskWorld",
        "--profile",
        "desk",
        "--window-mode",
        env["DECK_HOST_WINDOW_MODE"],
        "--url",
        URL,
        "--health",
        HEALTH,
        "--health-timeout",
        "20",
        "--spawn",
        f"{sys.executable} server.py",
        "--spawn-cwd",
        str(SYS),
    ]
    print("DeskWorld - Deck Host")
    print(f"  url: {URL}")
    return subprocess.call(cmd, env=env)


if __name__ == "__main__":
    raise SystemExit(main())
