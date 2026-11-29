import json
import os

DATA_FILE = os.path.join("sample_data", "reports.json")


def load_reports(path=DATA_FILE):
    """Read reports from a JSON file. Return an empty list if the file doesn't exist."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(f"Warning: {path} is corrupted. Starting with an empty list.")
        return []


def save_reports(reports, path=DATA_FILE):
    """Write the list of reports to a JSON file."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(reports, f, indent=2)