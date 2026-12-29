### 2. `notes.py`

```python
import json
import sys
from datetime import datetime
from pathlib import Path

STORE = Path("notes.json")


def load_notes() -> list[dict]:
    if not STORE.exists():
        return []
    return json.loads(STORE.read_text(encoding="utf-8"))


def save_notes(notes: list[dict]) -> None:
    STORE.write_text(json.dumps(notes, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python notes.py [add <text> | list]")
        return 1

    cmd = sys.argv[1]
    notes = load_notes()

    if cmd == "add" and len(sys.argv) >= 3:
        text = " ".join(sys.argv[2:])
        notes.append({"created_at": datetime.now().isoformat(timespec="seconds"), "text": text})
        save_notes(notes)
        print("Saved.")
        return 0

    if cmd == "list":
        for i, item in enumerate(notes, start=1):
            print(f"{i}. [{item['created_at']}] {item['text']}")
        return 0

    print("Unknown command.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
