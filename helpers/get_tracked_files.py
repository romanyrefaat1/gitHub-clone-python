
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


def parse_jitignore() -> list[dict]:
    rules = []

    jit_ignore_path = Path.cwd() / static_vars.JIT_IGNORE_NAME

    if not jit_ignore_path.is_file():
        return rules

    with open(jit_ignore_path, "r", encoding="utf-8") as f:
        for line in f.read().splitlines():

            line = line.strip()

            # Skip empty lines and comments
            if not line or line.startswith("#"):
                continue

            root_only = line.startswith("/")
            folders_only = line.endswith("/")

            # Remove rule markers
            pattern = line.strip("/")

            if not pattern:
                continue

            rules.append({
                "pattern": pattern,
                "root_only": root_only,
                "folders_only": folders_only
            })

    return rules


def should_ignore(path: Path, rules: list[dict]) -> bool:
    curr_dir = Path.cwd()

    for rule in rules:
        pattern = rule["pattern"]
        root_only = rule["root_only"]
        folders_only = rule["folders_only"]

        # Check whether the name matches
        if path.name != pattern:
            continue

        # Only ignore directories if folders_only
        if folders_only and not path.is_dir():
            continue

        # Only ignore root-level items if root_only
        if root_only and path.parent != curr_dir:
            continue

        return True

    return False


def get_tracked_files() -> list[Path]:
    files = get_all_files_under_folder(Path.cwd())
    rules = parse_jitignore()

    tracked = []

    for file in files:
        if not should_ignore(file, rules):
            tracked.append(file)

    return tracked
