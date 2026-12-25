from pathlib import Path
from static_vars import JIT_FOLDER_NAME
from helpers.update_index import update_index

def cmd_init():
    try:
        Path(JIT_FOLDER_NAME).mkdir(exist_ok=True)
        # objects
        objects_path = Path(JIT_FOLDER_NAME) / "objects"
        objects_path.mkdir(parents=True, exist_ok=True)
    
        # index
        update_index()
        return {"success": True, "error": None}
    except Exception as e:
        return {"success": False, "error": e}
