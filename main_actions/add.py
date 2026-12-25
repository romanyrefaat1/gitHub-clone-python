# staging
from pathlib import Path
import json
from helpers.hash import get_multiple_hashes
import static_vars
from helpers.objects.create_new_obj import create_multiple_new_blob
from helpers.get_files_that_can_be_tracked import get_files_that_can_be_tracked


def add_multiple_to_index(type, files_paths):
    index_path = Path(static_vars.JIT_FOLDER_NAME) / "index.json"
    hashes_to_add = get_multiple_hashes(type, files_paths)

    # Convert Path keys to repository-relative strings
    repo_root = Path.cwd().resolve()

    hashes_to_add = {
        Path(file_path).resolve().relative_to(repo_root).as_posix(): file_hash
        for file_path, file_hash in hashes_to_add.items()
    }

    with open(index_path, "r", encoding="utf-8") as file:
        curr_index_data = json.load(file)

    # Add or update staged files
    curr_index_data["changes"].update(hashes_to_add)

    with open(index_path, "w", encoding="utf-8") as file:
        json.dump(curr_index_data, file, indent=4, ensure_ascii=False)


def cmd_add(files_paths):

    if files_paths[0] == ".":
        if len(files_paths) > 1:
            print("Error 'add .' can't have more than 1 argument when . exists")
            return
        files_paths = get_files_that_can_be_tracked()

    
    index_path = Path(static_vars.JIT_FOLDER_NAME) / "index.json"
    #1. create blobs for each file
    res = create_multiple_new_blob(files_paths)
    print("res", res)
    n_successfully_staged = len(files_paths) - len(res["failed"]) - len(res["already_existed"])

    #2. add to index (stages)
    add_multiple_to_index("blob", files_paths=files_paths)

    print(f"Files failed to be staged: {res["failed"]}") if len(res["failed"]) else None
    print(f"Files that are already staged: {res["already_existed"]}") if res["already_existed"] else None
    print(f"Staged file{"s" if n_successfully_staged > 0 else ""} successfully") if n_successfully_staged else None
