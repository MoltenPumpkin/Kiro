"""
jar.py: the Jar of Secrets keeps the best score of each player.

Commands: add NAME SCORE, show, best, reload, quit
Scores are saved in scores.json after every add.
"""

import json
from pathlib import Path

SCORES = Path("scores.json")


def load_scores(path):
    """Return the scores saved in `path` as a dict, or {} if there's no file.

    A file that isn't valid JSON is reported and ignored.
    """
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print(f"{path.name} is damaged; starting fresh.")
        return {}


def save_scores(path, scores):
    """Write `scores` to `path` as JSON: 2-space indent, names in alphabetical
    order, and a newline at the end."""
    path.write_text(json.dumps(scores, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def add_score(scores, name, score):
    """Keep the best score per player. Return True if `score` is a new best."""
    if name not in scores or score > scores[name]:
        scores[name] = score
        return True
    return False


def main():
    scores = load_scores(SCORES)
    print(f"The jar holds {len(scores)} scores. Commands: add NAME SCORE, show, best, reload, quit")
    while True:
        words = input("> ").strip().split()
        if not words:
            continue
        command = words[0].lower()
        if command == "quit":
            break
        elif command == "add":
            if len(words) != 3 or not words[2].isdigit():
                print("Use: add NAME SCORE (a whole number)")
                continue
            name = words[1].lower()
            if add_score(scores, name, int(words[2])):
                print(f"New best for {name}: {scores[name]}")
            else:
                print(f"{name}'s best is still {scores[name]}")
            save_scores(SCORES, scores)
        elif command == "show":
            if not scores:
                print("The jar is empty.")
            ranked = sorted(scores, key=lambda n: (-scores[n], n))
            for i in range(len(ranked)):
                print(f"{i + 1}. {ranked[i]} {scores[ranked[i]]}")
        elif command == "best":
            if not scores:
                print("No scores yet.")
            else:
                winner = max(scores, key=lambda n: scores[n])
                print(f"Best: {winner} with {scores[winner]}")
        elif command == "reload":
            scores = load_scores(SCORES)
            print(f"Reloaded {len(scores)} scores.")
        else:
            print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
