# ChatGPT Conversation Parser

Turn raw OpenAI exports into clean, readable, and actually usable conversation archives.

---

## Overview

This tool parses OpenAI conversation export data and converts it into structured, human-readable Markdown files.

It supports both legacy single-file exports and newer multi-part (sharded) exports. Each conversation is preserved as its own file, with timestamps and formatting that make it easy to scan, revisit, and reuse.

The goal is simple: take something messy and make it useful.

---

## Why This Exists

OpenAI exports are powerful—but not exactly user-friendly.

Large JSON files, fragmented data, and embedded metadata make it difficult to:
- browse past conversations  
- track ideas over time  
- reuse previous work  

This project exists to bridge that gap.

---

## Features

- Supports legacy `conversations.json` exports  
- Supports sharded `conversations-*.json` exports  
- Outputs one Markdown file per conversation  
- Formats messages with timestamps  
- Preserves recent activity via file modified dates  
- Strips common assistant boilerplate for readability  

---

## Input

Place your exported conversation files into the `data/` directory:

- `conversations.json` (legacy)
- or `conversations-*.json` (multi-part exports)

---

## Output

Generated files are written to `output_md/`:

- One Markdown file per conversation  
- Clean, readable formatting  
- Easy to browse locally or feed into other tools  

---

## Output Format

Messages are structured for readability and scanning:

### 🧑 User — 2025-09-06 14:51
^
Message text...

---

### 🤖 Assistant — 2025-09-06 14:52
^
Message text...

---

The `^` marker visually anchors each message to its header, making long conversations easier to follow at a glance.

---

## Usage

Run the parser from the project directory:

```
python3 main.py
```

---

## Notes

- The `data/` and `output_md/` folders are ignored by Git  
- Some system or tool-generated content may appear depending on export data  

---

## Philosophy

Raw exports are archives.

This turns them into something you can actually work with.

---

Created by Karmaklysm  
Part of an ongoing effort to make personal data actually usable.