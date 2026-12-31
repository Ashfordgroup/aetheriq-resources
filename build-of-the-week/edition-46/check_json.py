"""Edition 46 Build of the Week: check model-style JSON against a small schema.

Stdlib only. Sorts failures into two kinds:
- wrong shape (missing field, wrong type, extra field)
- wrong facts (shape passes, value fails a plain business rule)
Run: python3 check_json.py
"""
import json

SCHEMA = {
    "invoice_id": str,
    "supplier": str,
    "total_usd": (int, float),
    "paid": bool,
}
REQUIRED = list(SCHEMA)

SAMPLES = [
    '{"invoice_id": "INV-1", "supplier": "Acme", "total_usd": 120.0, "paid": true}',
    '{"invoice_id": "INV-2", "supplier": "Acme", "total_usd": "120", "paid": true}',
    '{"invoice_id": "INV-3", "total_usd": 55.0, "paid": false}',
    '{"invoice_id": "INV-4", "supplier": "Acme", "total_usd": -40.0, "paid": false}',
    '{"invoice_id": "INV-5", "supplier": "Acme", "total_usd": 75.0, "paid": false, "note": "rush"}',
    'not json at all',
]

def shape_errors(obj):
    errs = []
    if not isinstance(obj, dict):
        return ["not an object"]
    for f in REQUIRED:
        if f not in obj:
            errs.append(f"missing field: {f}")
    for k, v in obj.items():
        if k not in SCHEMA:
            errs.append(f"extra field: {k}")
        elif not isinstance(v, SCHEMA[k]) or isinstance(v, bool) and SCHEMA[k] is not bool:
            errs.append(f"wrong type: {k}")
    return errs

def fact_errors(obj):
    errs = []
    if isinstance(obj.get("total_usd"), (int, float)) and obj["total_usd"] < 0:
        errs.append("total_usd is negative")
    return errs

shape_fail = fact_fail = passed = 0
for raw in SAMPLES:
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError:
        shape_fail += 1
        print("SHAPE FAIL (not JSON):", raw[:40])
        continue
    se, fe = shape_errors(obj), fact_errors(obj)
    if se:
        shape_fail += 1
        print("SHAPE FAIL:", obj.get("invoice_id"), se)
    elif fe:
        fact_fail += 1
        print("FACT FAIL (shape ok):", obj.get("invoice_id"), fe)
    else:
        passed += 1
        print("PASS:", obj.get("invoice_id"))

print(f"\nTotals: {passed} pass, {shape_fail} shape failures, {fact_fail} fact failures")
print("A schema (structured outputs) fixes the shape failures at write time.")
print("It cannot fix the fact failures. A person or a rule still has to read the values.")
