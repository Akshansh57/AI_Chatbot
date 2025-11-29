# storage.py
import json
from pathlib import Path

DATA_FILE = Path("candidate_data.json")


def save_candidate(data: dict):
    """Save candidate data to JSON (simulated)."""
    if DATA_FILE.exists():
        all_data = json.loads(DATA_FILE.read_text())
    else:
        all_data = []

    all_data.append(data)
    DATA_FILE.write_text(json.dumps(all_data, indent=2))


def load_candidates():
    """Load all candidate data."""
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []
