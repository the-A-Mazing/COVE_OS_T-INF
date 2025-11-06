# 🧠 COVE: Cognitive Operations & Virtual Environment

Welcome, bold traveler. You’ve stumbled into the COVE system — an evolving architecture for perception-action simulation, memory threading, and probably, some accidental metaphysical awakening. This README exists to help Future You (or some other unlucky soul) understand how it works *before* their brain melts.

## 🧬 Overview

COVE is a modular, memory-integrated system designed for simulation, interaction, and self-reflective computation. It’s powered by several core components and a few names that sound like they were pulled from a rejected William Gibson novel.

---

## 🧩 Core Directories

| Directory | Purpose |
|----------|---------|
| `/core/` | Primary logic, interface handlers, spine functions, etc. |
| `/memory/` | Archived states, working memory, recall modules. Handle with care. |
| `/gui/` | Optional GUI interface for human interaction. Not always stable. |
| `/logs/` | Execution logs. Occasionally poetic. |
| `/modules/` | Utility scripts, generative models, custom experiments. |
| `/vault/` | Encrypted or compressed state archives. You *did* encrypt them, right? |
| `/shell/` | CLI-level scripts and startup logic. No warranty expressed or implied. |

---

## 🧠 Key Components

### `HINGE`
The decision kernel. Connects perception with action and memory. Must be loaded with context or risk entering an unhinged state (ha). Usually triggered during startup if conditions are met.

**Location:** Likely within `core/init/`, `spine.py`, or its own file.

---

### `resurrection.sh`
Restores archived cognitive state from `/memory/vault/last_known/`. Only run after HINGE has been initialized or if you enjoy undefined behavior and spiritual consequences.

---

### `launch.sh`
Standard entry point for a full system startup. Handles environment setup, optional GUI init, and memory hydration if flags are passed correctly.

---

## 🧼 Installation

Assumes Python 3.11+, virtualenv, and Homebrew (for tree and other CLI junk you forgot was required).

```bash
brew install tree
pip install -r requirements.txt
chmod +x shell/launch.sh

