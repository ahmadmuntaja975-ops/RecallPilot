# RecallPilot

Build an adaptive flashcard review calendar from recall scores.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Supply the date of the latest practice session and each card’s chronological ratings from 0 to 5. Intervals follow an SM-2 style rule.

## Example input

```json
{
  "today": "2026-12-17",
  "history": {
    "vectors": [
      5,
      4,
      4
    ],
    "pointers": [
      4,
      1
    ]
  }
}
```

## Example result

```json
{
  "vectors": {
    "days": 16,
    "due": "2027-01-02",
    "ease": 2.6
  },
  "pointers": {
    "days": 1,
    "due": "2026-12-18",
    "ease": 1.96
  }
}
```

## Reference check

The built-in test evaluates `output["pointers"]["days"] == 1 and output["vectors"]["days"] == 16` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
