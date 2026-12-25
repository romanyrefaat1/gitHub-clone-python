from pathlib import Path
from static_vars import JIT_FOLDER_NAME
from datetime import datetime, timezone
import json


def update_index(obj={}):
    index_path = Path(JIT_FOLDER_NAME) / "index.json"
    index_path.touch()
    data = {
        "branch": "main", # this should be the current active branch
        "last_tree": None,
            "parent_commit": None,
            "author": None,
            "timestamp": datetime.now(timezone.utc).timestamp(),
            "changes": {}
            }

    data.update(obj)
    with open(index_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)