# Edition 19 Build of the Week — Audit What Your Chatbot Remembers

Time: about 30 minutes. Cost: $0. Runs on your own machine; no cloud account, no API key.

Edition 19's explainer: a chatbot's memory is a set of notes an app saves outside
the model — and deleting a chat does not delete a saved memory made from it.
This build makes that visible: you export or copy your saved-memory / notes
files into one folder, and a small script lists every item and flags the ones
that look like personal data, so a person can review, correct, or delete them.

## What you need

- Python 3.10 or newer (standard library only — nothing to install)
- A folder of text (.txt / .md) or JSON files that hold saved memories or notes
  (for example, an export from your AI app, or notes you copy by hand)

## Steps

1. Make a folder called `memory-export` and put your files in it.

2. Save this as `memory_audit.py`:

   ```python
   import json, re, sys
   from pathlib import Path

   PATTERNS = {
       "email address": r"[\w.+-]+@[\w-]+\.[\w.]+",
       "phone number": r"\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b",
       "card-like number": r"\b(?:\d[ -]?){13,16}\b",
   }

   def items_from(path):
       text = path.read_text(encoding="utf-8", errors="replace")
       if path.suffix == ".json":
           try:
               data = json.loads(text)
               if isinstance(data, list):
                   return [str(x) for x in data]
               return [f"{k}: {v}" for k, v in data.items()]
           except json.JSONDecodeError:
               pass
       return [line.strip() for line in text.splitlines() if line.strip()]

   folder = Path(sys.argv[1] if len(sys.argv) > 1 else "memory-export")
   total, flagged = 0, 0
   for path in sorted(folder.rglob("*")):
       if path.is_file() and path.suffix in {".txt", ".md", ".json"}:
           for item in items_from(path):
               total += 1
               hits = [name for name, pat in PATTERNS.items() if re.search(pat, item)]
               mark = f"  <-- REVIEW: {', '.join(hits)}" if hits else ""
               if hits:
                   flagged += 1
               print(f"{path.name}: {item[:120]}{mark}")
   print(f"\n{total} saved items, {flagged} flagged for review.")
   ```

3. Run it:

   ```
   python3 memory_audit.py memory-export
   ```

4. Read the output. Every line is one saved item. Lines marked `REVIEW` contain
   a pattern that looks like personal data.

5. Act on what you find, in the app itself: correct a wrong note, delete a note
   you no longer want kept, or turn memory off. Remember the Edition 19 rule:
   delete the saved memory itself — deleting the original chat alone does not
   remove it.

## What you learned

Memory is a store you can inspect. If you can list it, you can govern it:
review it on a schedule, keep personal data out of it, and delete on purpose,
not by accident.
