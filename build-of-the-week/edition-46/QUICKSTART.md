# Build of the Week — Edition 46: Check JSON shape vs facts

A 20-minute, standard-library-only exercise that goes with AetherIQ Edition 46 (Structured Outputs).

1. Run it: `python3 check_json.py`
2. Read the totals line. Sample outputs fail in two different ways: wrong shape, and right shape with a wrong fact (a negative invoice total).
3. Change one sample: give INV-4 a positive total and watch it pass. Then change INV-2's total from text to a number and watch its shape failure clear.
4. Takeaway: a schema enforced during generation (structured outputs / constrained decoding) removes the shape failures before your code ever sees them. It does nothing about the fact failures. Keep a value check.

No installs, no API key, no network.
