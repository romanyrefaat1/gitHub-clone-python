# On branch main
# Your branch is ahead of 'origin/main' by 1 commit. # skip
#   (use "git push" to publish your local commits) # skip

# Changes to be committed: (staged)
#   (use "git restore --staged <file>..." to unstage)
#         new file:   utils.py
# new file:, modified:, deleted:, renamed:

# Changes not staged for commit:
#   (use "git add <file>..." to update what will be committed)
#   (use "git restore <file>..." to discard changes in working directory)
#         modified:   main.py
#         deleted:    old_script.py

# Untracked files:
#   (use "git add <file>..." to include in what will be committed)
#         notes.txt
#         temp/

from helpers.index_file import read_index
from helpers.get_all_files_under_folder import get_all_files_under_folder
from pathlib import Path
from helpers.hash import hash_sha_1

def cmd_status():
    # data i need to collect:
        # current branch ++
        # staged changes ++
        # files that are staged but you have modified/deleted since the last stage ++
        # files you have not tracked with (add <file>) yet ++
    index_data = read_index()["content"]
    print("INDEX_DATA:", index_data)
    curr_branch = index_data["branch"]
    curr_staged_changes = index_data["changes"] # subfolder/xyz.md

    # files you have not tracked with add file yet
    curr_path = Path().cwd()
    files_not_tracked = get_all_files_under_folder(curr_path) # full path # starts at all files in the folder

    for i, path in enumerate(files_not_tracked):
        path = files_not_tracked[i]
        str_path = str(path)
        if any(str_path.endswith(staged_change) for staged_change in curr_staged_changes):
            files_not_tracked.pop(i)
        files_not_tracked[i] = str(files_not_tracked[i].resolve().relative_to(curr_path.resolve()))

    # files that are staged but you have modified/deleted since the last stage
    staged_and_changed = []
    # loop on all key, hash in curr_staged_changes.items()
        # if the file at key path doesn't exist add it
        # else:
            # if the hash at the file path isn't the same as stored add it
    root_path = Path().cwd().resolve()
    for key, staged_hash in curr_staged_changes.items():
        path = root_path / key
        path_resolved = path.resolve().relative_to(root_path)
        # if the file at key path doesn't exist add it
        if not path.is_file():
            staged_and_changed.append({"path": path, "reason": "Deleted or renamed"})
            continue

        actual_hash = hash_sha_1("blob", path)
        if staged_hash != actual_hash:
            staged_and_changed.append({"path": path_resolved, "reason": "Modified"})


    unstaged_str = "\n\t".join(
            f"{item['reason']}: {item['path']}" for item in staged_and_changed
        )

    print(f"""On branch {curr_branch}
    (skipped some values here until we apply branching, source file: main_actions/status.py)


    Changes to be committed:
        (use "git restore --staged <file>..." to unstage) # not applied
\t\t{'\n\t\t'.join(set(curr_staged_changes.keys()))}

    Changes not staged for commit:
        (use "git add <file>..." to update what will be committed)
        (use "git restore <file>..." to discard changes in working directory) # not yet implemented
            {unstaged_str}

    Untracked files:
        (use "git add <file>..." to include in what will be committed)
        \t{'\n\t\t'.join(files_not_tracked)}
""")

