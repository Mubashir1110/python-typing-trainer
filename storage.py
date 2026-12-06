import json
from datetime import datetime
from pathlib import Path

SCORES_FILE = Path(__file__).parent / "scores.json"


def load_scores() -> list[dict]:
    if not SCORES_FILE.exists():
        return []
    try:
        with SCORES_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_score(category: str, wpm: float, accuracy: float) -> list[dict]:
    scores = load_scores()
    scores.append({
        "category": category,
        "wpm": round(wpm, 1),
        "accuracy": round(accuracy, 1),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    # Keep top 5 scores sorted by WPM, then accuracy
    scores.sort(key=lambda item: (item["wpm"], item["accuracy"]), reverse=True)
    top_scores = scores[:5]

    with SCORES_FILE.open("w", encoding="utf-8") as file:
        json.dump(top_scores, file, indent=2)

    return top_scores