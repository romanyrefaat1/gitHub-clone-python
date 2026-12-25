
from pathlib import Path
from static_vars import JIT_FOLDER_NAME
from datetime import datetime, timezone
import json
from helpers.rtrn import rtrn

def read_index():
    index_path = Path(JIT_FOLDER_NAME) / "index.json"
    try:
        with open(index_path, "r") as f:
            content = json.load(f)
            return rtrn({"content": content})
    except Exception as e:
        return rtrn({"success": False, "error": f"Error reading index: {e}"})

def update_index(obj=None):
    index_path = Path(JIT_FOLDER_NAME) / "index.json"
    index_path.parent.mkdir(parents=True, exist_ok=True)

    if obj is None:
        obj = {}

    default_data = {
        "branch": "main",
        "last_tree": None,
        "parent_commit": None,
        "author": None,
        "timestamp": datetime.now(timezone.utc).timestamp(),
        "changes": {}
    }

    if index_path.exists() and index_path.stat().st_size > 0:
        with open(index_path, "r", encoding="utf-8") as file:
            data = json.load(file)
    else:
        data = default_data

    data.update(obj)

    with open(index_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
