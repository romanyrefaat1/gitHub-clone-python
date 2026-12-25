from pathlib import Path
import static_vars
from helpers.hash import get_hash_split, split_hash, merge_hash
from helpers.rtrn import rtrn
import json
from datetime import datetime, timezone

def create_new_obj(type, file_path=None, file_content=None, update_object={}, not_hashable: list=[]):
    is_json = True

    if type == "blob":
        is_json = False
    
    try:
        if (not file_content):
            if is_json:
                with open(file_path, "r", encoding="utf-8") as f:
                    file_content = json.load(f)
                if (len(update_object.keys())):
                    file_content.update(update_object)
                    with open(file_path, "w", encoding="utf-8") as f:
                        print("file_content: ", file_content)
                        print(f)
                        json.dump(file_content, f, indent=4)
            else:
                with open(file_path, "r", encoding="utf-8") as f:
                    file_content = f.read()

        file_content_to_hash = {}
        if is_json:
            for key, value in file_content.items():
                if not (key in not_hashable):
                    file_content_to_hash[key] = value
        hash_splited = get_hash_split(type, file_data=(file_content_to_hash if is_json else file_content))

        # if type == "tree":
        #     file_content["tree"] = hash_splited[0] + hash_splited[1]

        obj_path = Path(static_vars.JIT_FOLDER_NAME) / "objects" / hash_splited[0] / hash_splited[1]

        #check if that exist file is stored
        if Path(obj_path).is_file():
            return rtrn({"code": 73, "file_content": file_content, "file_hash": merge_hash(hash_splited)})
        

        #create the dir that's inside /objects first if not exists
        folder_path = Path(static_vars.JIT_FOLDER_NAME) / "objects" / hash_splited[0]
        folder_path.mkdir(exist_ok=True, parents=True)
        with open(obj_path, "w", encoding="utf-8") as obj:
            file_content_json = json.dumps(file_content)
            obj.write(f"{type} \0{file_content_json}")

            return rtrn({"code": 73, "file_content": file_content, "file_hash": merge_hash(hash_splited)})
    except Exception as e:
        print(f"Error creating object at '{file_path}': {e}")
        return rtrn({"success": False, "error": e, "file_content": None, "file_hash": None})
        
def create_multiple_new_blob(files_paths):
    failed = []
    already_existed = []
    for file_path in files_paths:
        res = create_new_obj("blob", file_path)
        if (res["success"] == False):
            print(f"Failed to create blob at {file_path}")
            failed.append(file_path)
        if (res["code"] == 73):
            # print(f"File {file_path} is already staged")
            already_existed.append(file_path)

    return rtrn({"failed": failed, "already_existed": already_existed})

def create_new_tree(last_tree_hash, changes):
    # open last tree
    # new_tree = last_tree["content"].update(changes)
    # hash and save the new tree by create_new_obj

    last_tree_content = {"content": {}, "created_at": None}
    if (last_tree_hash):
        last_tree_hash_split = split_hash(last_tree_hash)
        last_tree_path = Path(static_vars.JIT_FOLDER_NAME) / "objects" / last_tree_hash_split[0] / last_tree_hash_split[1]
        with open(last_tree_path, "r", encoding="utf-8") as last_t_c:
            last_t_c_cut_type = last_t_c.read()[6:]
            print("LAST_T_C: ", last_t_c_cut_type)
            last_tree_content = json.loads(last_t_c_cut_type)

    new_tree = last_tree_content.copy()
    new_tree["content"].update(changes)
    new_tree["created_at"] = datetime.now(timezone.utc).timestamp()

    return create_new_obj("tree", file_content=new_tree)