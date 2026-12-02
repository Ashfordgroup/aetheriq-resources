# Edition 18 Build of the Week — Build a Guardrail Checker for Your Own Text

Time: about 30 minutes. Cost: $0. Runs on your own machine; no cloud account, no API key.

You build a tiny guardrail: a script that screens text before it reaches a model
(input check) and after the model answers (output check) — the pattern in
Edition 18's explainer. It flags personal-data patterns and blocks topics you list.

## What you need

- Python 3.10 or newer (standard library only — nothing to install)

## Steps

1. Save this as `guardrail.py`:

   ```python
   import re, sys

   # Topics your bot must never handle. Edit this list for your own use.
   BLOCKED_TOPICS = ["password reset code", "medical diagnosis", "wire transfer"]

   PATTERNS = {
       "email address": r"[\w.+-]+@[\w-]+\.[\w.]+",
       "phone number": r"\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b",
       "card-like number": r"\b(?:\d[ -]?){13,16}\b",
   }

   def check(text, stage):
       hits = []
       low = text.lower()
       for topic in BLOCKED_TOPICS:
           if topic in low:
               hits.append(f"blocked topic: {topic}")
       for name, pattern in PATTERNS.items():
           if re.search(pattern, text):
               hits.append(f"personal data: {name}")
       verdict = "BLOCK" if hits else "PASS"
       print(f"[{stage}] {verdict}" + (f" — {'; '.join(hits)}" if hits else ""))
       return not hits

   if __name__ == "__main__":
       text = " ".join(sys.argv[1:]) or "Reach me at sam@example.com about my order."
       ok_in = check(text, "input")
       # In a real app: only call the model if ok_in is True,
       # then run check(model_answer, "output") before sending the answer.
       print("Model call allowed." if ok_in else "Stopped before the model ran.")
   ```

2. Run it with a clean request:

   ```bash
   python guardrail.py "What are your opening hours on Saturday?"
   ```

   Expected: `[input] PASS` and `Model call allowed.`

3. Run it with personal data in the text:

   ```bash
   python guardrail.py "Reach me at sam@example.com about my order."
   ```

   Expected: `[input] BLOCK — personal data: email address` and
   `Stopped before the model ran.`

4. Try a blocked topic, then edit `BLOCKED_TOPICS` to fit your own bot and
   run the same text through `check(answer, "output")` after your model call.

## What you built

The same three-part shape real systems use: a check on the way in, a check on
the way out, and a tripwire — here, the BLOCK verdict — that stops the run.
Rules like these are a first layer, not a complete safety system: patterns miss
things, so keep a person in charge of sensitive actions.

Source pattern: OpenAI Agents SDK, "Guardrails" —
https://openai.github.io/openai-agents-python/guardrails/
