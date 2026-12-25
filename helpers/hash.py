from hashlib import sha1
from pathlib import Path

def hash_sha_1(type: str, file_path: str | Path="", file_data=None):
    if (file_data):
        h1 = sha1(f"{type} \0{file_data}".encode("utf-8"))
        return h1.hexdigest()
    
    # hash the type
    h1 = sha1(f"{type} \0".encode("utf-8"))
    # open the file in binary mode
    with open(file_path, "rb") as file:
        # read every 6553 bytes if they aren't ""(nothing) do the body
        while (chunk := file.read(6553)) != b"":
            # update the hash with the new chunk
            h1.update(chunk)
    return h1.hexdigest()

def get_multiple_hashes(type: str, files_paths: str, hash_type="sha1"):
    hashes = {}
    for file_path in files_paths:
        if hash_type == "sha1":
            hashes.update({file_path: hash_sha_1(type, file_path)})
    return hashes

def split_hash(hash):
    return [hash[0:2], hash[2:]]

def merge_hash(hash: list):
    return hash[0] + hash[1]

def get_hash_split(type: str, file_path="", file_data: object | None=None, hash_type="sha1"):
    curr_hash = ""
    if (hash_type == 'sha1'):
        if file_data:
            curr_hash = hash_sha_1(type, file_data=file_data)
        else:
            curr_hash = hash_sha_1(type, file_path=file_path)

    return split_hash(curr_hash)

def get_multiple_hashes_split(type: str, files_paths: str, hash_type="sha1"):
    hashes = []
    for file_path in files_paths:
        hashes.append(get_hash_split(type, file_path))
    return hashes