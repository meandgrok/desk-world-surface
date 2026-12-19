#!/usr/bin/env python3
"""DeskWorld standalone: start the desk server and open it in your browser.

Works on Windows, macOS, and Linux with Python 3.9+ (standard library only).
Set POCKET_DESKTOP_PORT to use another port (default 43167).
"""

from __future__ import annotations

import os
import sys
import threading
import webbrowser
from pathlib import Path

sys.dont_write_bytecode = True

SYS = Path(__file__).resolve().parent / "desk_sys"
PORT = os.environ.get("POCKET_DESKTOP_PORT", "43167")


def main() -> int:
    if not (SYS / "server.py").is_file():
        print("DeskWorld: server missing", file=sys.stderr)
        return 1
    os.environ.setdefault("DESK_HOST", "127.0.0.1")
    os.environ["POCKET_DESKTOP_PORT"] = PORT
    os.chdir(SYS)
    sys.path.insert(0, str(SYS))
    if "--no-browser" not in sys.argv:
        threading.Timer(1.0, lambda: webbrowser.open(f"http://127.0.0.1:{PORT}/")).start()
    print(f"DeskWorld - http://127.0.0.1:{PORT}/  (Ctrl+C to stop)")
    import server  # noqa: E402

    server.main()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
