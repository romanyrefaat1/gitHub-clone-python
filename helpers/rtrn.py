from typing import Any

def rtrn(obj: dict[str, Any] | None = None) -> dict[str, Any]:
    default = {
        "success": True,
        "error": None,
        "code": 0,
    }
    if obj:
        default.update(obj)
    if default["success"] == False and default["code"] == 0:
        default["code"] = 1
    return default