import csv
import io
import json
import os
from datetime import datetime, timezone
from urllib.request import urlopen


def fetch_csv(url: str) -> list[dict]:
    with urlopen(url) as resp:
        text = resp.read().decode("utf-8")
    return list(csv.DictReader(io.StringIO(text)))


def main() -> None:
    meals = [
        r for r in fetch_csv(os.environ["SHEET_MEALS_CSV"])
        if r.get("Active (YES/NO)", "YES").strip().upper() == "YES"
    ]
    prep = fetch_csv(os.environ["SHEET_PREP_CSV"])
    groceries = fetch_csv(os.environ["SHEET_GROCERIES_CSV"])

    payload = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "meals": meals,
        "prep": prep,
        "groceries": groceries,
    }

    os.makedirs("data", exist_ok=True)
    with open("data/menu.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
