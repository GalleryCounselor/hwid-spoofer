# HWID Spoofer
# v1.3.7 build b4fbb7ef
import json
import time
from pathlib import Path

APP_NAME = "HWID Spoofer"
VERSION = "v1.3.7"
BUILD = "b4fbb7ef"

def load_settings():
    p = Path("config/settings.json")
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"application": APP_NAME, "version": VERSION}

def main():
    cfg = load_settings()
    print(f"{APP_NAME} {VERSION} ({BUILD})")
    print("settings keys:", list(cfg.keys()))
    for i in range(5):
        time.sleep(0.05)
    print("ready")

if __name__ == "__main__":
    main()
