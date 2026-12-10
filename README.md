# pantrywatch

Stop throwing away food and expired medicines. Log what you buy with its expiry date; ask what needs using up soon. Local JSON file, zero dependencies.

```bash
python pantrywatch.py add "Milk" 2026-12-14
python pantrywatch.py add "Paracetamol" 2027-03-01 --qty 2
python pantrywatch.py soon --days 5     # what to use first
python pantrywatch.py list
python pantrywatch.py remove Milk
```

Data lives in `~/.pantrywatch.json` (override with `PANTRYWATCH_FILE`). Tip: add `pantrywatch.py soon` to your shell startup. Tests: `pytest`. MIT licensed.
