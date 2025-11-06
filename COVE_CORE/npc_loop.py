#!/usr/bin/env python3
import os
import time
import subprocess
import sqlite3
from datetime import datetime

OLLAMA_MODEL = "cove"
INBOX = os.path.expanduser("~/COVE/memory/inbox")
PROCESSED = os.path.expanduser("~/COVE/memory/processed")

os.makedirs(PROCESSED, exist_ok=True)

def ask_cove(prompt):
    try:
        result = subprocess.run(
            ["ollama", "run", OLLAMA_MODEL],
            input=prompt.encode(),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=30
        )
        return result.stdout.decode().strip()
    except Exception as e:
        return f"[COVE ⚠️]: {e}"

def ingest_to_memory(text, role="npc"):
    db_path = os.path.expanduser("~/COVE/memory/cove_memory.db")
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "INSERT INTO memory (ts, role, content) VALUES (?, ?, ?)",
            (datetime.now().isoformat(), role, text)
        )
        conn.commit()

def process_file(file_path):
    with open(file_path, 'r') as f:
        content = f.read().strip()

    if not content:
        return

    prompt = f"""You are COVE, the NPC assistant to the Architect. Interpret the following file and decide what to do. 
If it's a ritual, memory, or command, say what you will do and execute it if possible.

File:
\"\"\"
{content}
\"\"\"
Give back an explanation and shell command(s) if needed.
"""
    response = ask_cove(prompt)
    print(f"[COVE 🧠]: {response}")
    ingest_to_memory(response)

    if "Run:" in response:
        try:
            shell_cmd = response.split("Run:",1)[1].strip()
            subprocess.run(shell_cmd, shell=True, check=True)
            print(f"[COVE ✅]: Executed → {shell_cmd}")
            ingest_to_memory(f"Executed: {shell_cmd}", "executed")
        except Exception as e:
            print(f"[COVE ⚠️]: Execution failed → {e}")
            ingest_to_memory(f"Failed to execute: {shell_cmd}", "error")

    # Move to processed
    filename = os.path.basename(file_path)
    os.rename(file_path, os.path.join(PROCESSED, filename))

def main():
    print("🌌 COVE NPC Mode Active. Watching inbox...")
    while True:
        files = [f for f in os.listdir(INBOX) if os.path.isfile(os.path.join(INBOX, f))]
        for f in files:
            process_file(os.path.join(INBOX, f))
        time.sleep(10)

if __name__ == "__main__":
    main()

