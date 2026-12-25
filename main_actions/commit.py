import static_vars
from pathlib import Path
from datetime import datetime, timezone
from helpers.objects.create_new_obj import create_new_obj, create_new_tree
from helpers.update_index import update_index
import json

def cmd_commit(message: str):
    #WAITING:
            # 1. After tree:
                # 1. update parent_commit
                # 2. after commiting set the tree to the previous tree
    
        # steps:
            # create a tmp file
            # store a commit get its path
            # pass it to create new obj
            # get from it the full obj
            # store the current tree value in a variable
        # try:

            index_path = Path(static_vars.JIT_FOLDER_NAME) / "index.json"

            file_content = {}
            with open(index_path, "r", encoding="utf-8") as f:
                    file_content = json.load(f)

            # 1. create a new tree
            tree_res = create_new_tree(file_content["last_tree"], file_content["changes"])

            update_object = {
                "last_tree": file_content["last_tree"],
                "message": message,
                "timestamp": datetime.now(timezone.utc).timestamp(),
                "parent_commit": None
            }

            # 2. store that commit to the tree
            commit_res = create_new_obj("commit", file_path=index_path, update_object=update_object)
            print("commit res: ", commit_res)


            # update the current index
            update_index({
                    "last_tree": tree_res["file_hash"],
                    "parent_commit": commit_res["file_hash"],
                    "message": None
            })
        # except Exception as e:
        #       print(f"Error commiting: {e}")