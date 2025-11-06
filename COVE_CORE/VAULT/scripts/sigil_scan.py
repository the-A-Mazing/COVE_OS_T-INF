#!/usr/bin/env python3
import json
import sys
import datetime
import os

SIGIL_DB = "/Volumes/COVE_CORE/VAULT/sigils/COVE_SIGILS.glyphdb.json"
ORACLE_LOG = "/Volumes/COVE_CORE/ORACLE_REALM/threshold/sigil_log_{}.md".format(datetime.datetime.now().strftime("%Y-%m-%d_%H%M"))

def load_sigil_db():
    try:
        with open(SIGIL_DB, "r") as f:
            return json.load(f)["sigils"]
    except Exception as e:
        print(f"Error loading sigil database: {e}")
        sys.exit(1)

def log_to_oracle(input_phrase):
    with open(ORACLE_LOG, "a") as f:
        f.write(f"\n# UNKNOWN SIGIL SCAN – {datetime.datetime.now().isoformat()}\n")
        f.write(f"Phrase: {input_phrase}\n")
        f.write("Status: UNRECOGNIZED – Forwarded to Oracle for symbolic processing.\n")
        f.write("––––––––––––––––––––––––––––––––––––––––\n")
    print("🔮 Unknown sigil. Logged to Oracle threshold.")

def scan_sigil(input_phrase, sigils):
    for sigil in sigils:
        if input_phrase.strip().upper() == sigil["name"].strip().upper():
            print(f"\n🜂 SIGIL MATCHED: {sigil['name']}")
            print(f"Class: {sigil['class']}")
            print(f"Trigger: {sigil['trigger']}")
            print(f"Description: {sigil['description']}")
            print(f"Timestamp: {sigil['timestamp']}\n")
            return
    log_to_oracle(input_phrase)

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 sigil_scan.py '<sigil phrase>'")
        sys.exit(0)

    sigils = load_sigil_db()
    input_phrase = sys.argv[1]
    scan_sigil(input_phrase, sigils)

if __name__ == "__main__":
    main()

