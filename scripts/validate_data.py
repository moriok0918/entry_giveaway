#!/usr/bin/env python3
"""Validate docs/data/giveaways.json against references/data-schema.md."""
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "docs" / "data" / "giveaways.json"

METHODS = {"web", "sns", "line", "app", "closed", "postcard"}
GENRES = {"食品", "飲料", "コスメ", "家電", "金券", "エンタメ", "その他"}
REQUIRED = [
    "id", "title", "organizer", "prize", "winners", "winners_unit",
    "start_date", "deadline", "method", "method_detail",
    "purchase_required", "genre", "eligibility", "announcement",
    "official_url", "verified_at",
]


def parse_dt(value):
    return datetime.fromisoformat(value)


def main():
    errors = []
    data = json.loads(DATA.read_text(encoding="utf-8"))
    if data.get("timezone") != "Asia/Tokyo":
        errors.append("timezone must be Asia/Tokyo")
    try:
        parse_dt(data["updated_at"])
    except Exception:
        errors.append("updated_at must be ISO 8601")
    seen = set()
    for i, g in enumerate(data.get("giveaways", [])):
        label = g.get("id", f"index {i}")
        for key in REQUIRED:
            if key not in g:
                errors.append(f"{label}: missing {key}")
        if g.get("id") in seen:
            errors.append(f"{label}: duplicate id")
        seen.add(g.get("id"))
        if g.get("method") not in METHODS:
            errors.append(f"{label}: bad method {g.get('method')}")
        if g.get("genre") not in GENRES:
            errors.append(f"{label}: bad genre {g.get('genre')}")
        if not isinstance(g.get("purchase_required"), bool):
            errors.append(f"{label}: purchase_required must be bool")
        if g.get("winners") is not None and not isinstance(g.get("winners"), int):
            errors.append(f"{label}: winners must be int or null")
        try:
            deadline = parse_dt(g["deadline"])
            if deadline.tzinfo is None:
                errors.append(f"{label}: deadline needs a timezone")
        except Exception:
            errors.append(f"{label}: deadline must be ISO 8601")
        if g.get("start_date") is not None:
            try:
                datetime.strptime(g["start_date"], "%Y-%m-%d")
            except Exception:
                errors.append(f"{label}: start_date must be YYYY-MM-DD or null")
        try:
            datetime.strptime(g["verified_at"], "%Y-%m-%d")
        except Exception:
            errors.append(f"{label}: verified_at must be YYYY-MM-DD")
        url = g.get("official_url", "")
        if not url.startswith("https://"):
            errors.append(f"{label}: official_url must be https")
    if errors:
        print("INVALID:")
        for e in errors:
            print(" -", e)
        return 1
    print(f"OK: {len(data.get('giveaways', []))} giveaways, updated_at={data.get('updated_at')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
