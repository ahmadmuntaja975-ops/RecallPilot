"""Build an adaptive flashcard review calendar from recall scores."""
import argparse
import json
from pathlib import Path
from datetime import date, timedelta


def analyze(today, history):
    plan = {}
    for card, scores in history.items():
        ease, streak, days = 2.5, 0, 1
        for score in scores:
            if score not in range(6):
                raise ValueError("Ratings must be 0 to 5")
            streak = streak + 1 if score >= 3 else 0
            days = 1 if streak < 2 else 6 if streak == 2 else round(days * ease)
            ease = max(1.3, ease + .1 - (5 - score) * (.08 + (5 - score) * .02))
        due = date.fromisoformat(today) + timedelta(days=days)
        plan[card] = dict(days=days, due=due.isoformat(), ease=round(ease, 2))
    return plan


EXAMPLE = {'today': '2026-12-17', 'history': {'vectors': [5, 4, 4], 'pointers': [4, 1]}}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["pointers"]["days"] == 1 and output["vectors"]["days"] == 16):
        raise AssertionError(output)
    print("Reference case passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    args = parser.parse_args()
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
