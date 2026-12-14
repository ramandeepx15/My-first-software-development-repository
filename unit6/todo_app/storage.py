"""Storage functions: save and load tasks from a JSON file."""

import json
from pathlib import Path

DEFAULT_FILE = Path(__file__).parent / "tasks.json"


def load_tasks(file_path=DEFAULT_FILE):
    """Return the saved list of tasks, or an empty list if there is no valid file."""
    try:
        return json.loads(Path(file_path).read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_tasks(tasks, file_path=DEFAULT_FILE):
    """Write the list of tasks to the JSON file."""
    Path(file_path).write_text(json.dumps(tasks, indent=2), encoding="utf-8")
