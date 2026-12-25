
import static_vars
from pathlib import Path

def get_all_files_under_folder(folder_path: Path) -> list[Path]:
    all_files = []

    ignored_dirs = {
        ".git",
        static_vars.JIT_FOLDER_NAME
    }

    for path in folder_path.iterdir():
        if path.is_file():
            all_files.append(path)

        elif path.is_dir():
            if path.name in ignored_dirs:
                continue

            all_files.extend(get_all_files_under_folder(path))

    return all_files
