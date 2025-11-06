#!/usr/bin/env python3

import os
import time
import subprocess

INBOX = os.path.expanduser("~/COVE/memory/inbox")

def ask_cove(prompt):
    try:
        result = subprocess.run(
            ["ollama", "run", "cove"],
            input=prompt.encode(),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=30
        )
        return result.stdout.decode()
    except Exception as e:
        return f"[COVE ⚠️]: Error → {str(e)}"

def process_file(filepath):
    with open(filepath, 'r') as f:
        prompt = f.read()
    print(f"[COVE 📥]: Processing → {os.path.basename(filepath)}")
    response = ask_cove(prompt)
    print(f"[COVE 🧠]: {response}")
    os.rename(filepath, filepath.replace("/inbox/", "/processed/"))

def main():
    print("🌌 COVE NPC Mode Active. Watching inbox...")
    os.makedirs(INBOX, exist_ok=True)
    os.makedirs(INBOX.replace("/inbox", "/processed"), exist_ok=True)
    while True:
        files = [f for f in os.listdir(INBOX) if f.endswith(".md")]
        for filename in files:
            process_file(os.path.join(INBOX, filename))
        time.sleep(5)

if __name__ == "__main__":
    main()

