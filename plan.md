## Implementation roadmap

This is the order I'd recommend for your Python Git clone.

1. `git status`**&#x20;— Repository state**

   Learn the difference between the working directory, index, and HEAD.

   **Your task:** Implement all seven file states listed above.
2. `git diff`**&#x20;— Compare changes**

   Learn how Git identifies exactly what changed.

   Implement:
   - `jit diff` — working directory vs staging area.
   - `jit diff --cached` — staging area vs latest commit.
   - `jit diff HEAD` — working directory vs latest commit.

   This is where you'll learn about line-based diffs.
3. `git log`**&#x20;— Commit history**

   Display previous commits.

   Implement:
   - Commit hash.
   - Author.
   - Date.
   - Commit message.
   - Parent commit.

   Start with a simple chronological history.
4. `git show`**&#x20;— Inspect a commit**

   Display a particular commit and its changes.

   Implement `jit show [commit_hash]`.

   This will help you understand how commit objects reference trees and parent commits.
5. `git rm`**&#x20;— Remove tracked files**

   Learn the difference between removing a file from the working directory and removing it from the staging area.

   Implement:
   - `jit rm file.txt`
   - `jit rm --cached file.txt`
6. `git restore`**&#x20;— Undo changes**

   Implement:
   - `jit restore file.txt`
   - `jit restore --staged file.txt`

   Understand the difference between restoring from HEAD and restoring from the index.
7. `git branch`**&#x20;and&#x20;**`git switch`**&#x20;— Branching**

   This is a major milestone.

   Implement:
   - Create branches.
   - List branches.
   - Switch branches.
   - Track the current branch.
   - Maintain separate commit histories.

   You'll need to understand how HEAD works.
8. `git merge`**&#x20;— Combining branches**

   Learn how Git combines two histories.

   Start with fast-forward merges, then implement three-way merges and basic conflict detection.
9. `git clone`**&#x20;— Copy repositories**

   Clone an existing local repository first, then support remote URLs.
10. **Remote operations**

    Implement:
    - `git remote`
    - `git fetch`
    - `git push`
    - `git pull`

    This introduces remote-tracking branches and synchronization.