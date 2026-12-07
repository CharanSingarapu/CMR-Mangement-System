import os  # Folder creation and atomic file replacement kosam.
import json  # JSON encode/decode module.
from pathlib import Path  # Cross-platform path handling.


DATA_DIR = Path(__file__).resolve().parents[1] / "data"  # Project root lo data folder; terminal location tho sambandham ledu.


def load_json(filename, default=None):  # JSON read helper; missing file fallback.
    try:  # Read operations error handle chestham.
        with (DATA_DIR / filename).open("r", encoding="utf-8") as file:  # File read mode lo open.
            return json.load(file)  # Python list/dict ga load chestham.
    except FileNotFoundError:  # First run file missing normal case.
        return [] if default is None else default  # Empty list or caller fallback.
    except json.JSONDecodeError as error:  # Invalid JSON file catch.
        raise ValueError(f"Corrupt JSON in {filename}; repair before continuing") from error  # Invalid records overwrite kakunda stop.


def save_json(filename, records):  # Python data JSON file lo save chestham.
    os.makedirs(DATA_DIR, exist_ok=True)  # Folder missing ayithe create.
    path = DATA_DIR / filename  # Target path.
    temp = path.with_suffix(".tmp")  # Temporary file path.
    with temp.open("w", encoding="utf-8") as file:  # Temp file write mode lo open.
        json.dump(records, file, indent=4)  # Readable JSON format write.
    os.replace(temp, path)  # Complete write ayyaka original file replace.


def load_records(filename, factory):  # JSON list ni objects list ga reconstruct chese helper.
    rows = load_json(filename)  # Saved rows read.
    if not isinstance(rows, list):  # Records file list ga undali.
        raise ValueError(f"{filename} must contain a list")  # Bad format reject.
    return [factory(row) for row in rows]  # List comprehension: prathi row ni factory function tho object ga convert.
