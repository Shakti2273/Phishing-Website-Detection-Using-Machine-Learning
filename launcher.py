"""
launcher.py  —  PhishGuard EXE Entry Point
This file is what PyInstaller packages into the .exe.
Double-clicking the .exe will:
  1. Start the Flask server silently
  2. Open the browser automatically at localhost:5000
"""

import sys
import os
import threading
import webbrowser
import time

# ── Fix paths when running as a PyInstaller bundle ───────────────────────────
# When packaged as .exe, files are extracted to a temp folder (_MEIPASS).
# We must point Flask to the correct templates/model/static folders.
if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

os.chdir(BASE_DIR)

# ── Now import app AFTER fixing the path ─────────────────────────────────────
from app import app, load_model


def open_browser():
    """Wait briefly for Flask to start, then open the browser."""
    time.sleep(2.0)
    webbrowser.open("http://localhost:5000")


if __name__ == "__main__":
    print("[PhishGuard] Loading model...")
    load_model()

    print("[PhishGuard] Starting server at http://localhost:5000")
    browser_thread = threading.Thread(target=open_browser, daemon=True)
    browser_thread.start()

    # Run Flask — debug=False is required for .exe packaging
    app.run(
        debug=False,
        host="127.0.0.1",
        port=5000,
        use_reloader=False,
    )
    