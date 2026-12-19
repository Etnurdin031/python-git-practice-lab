# Python Git Practice Lab

Practice Python and Git together. Follow every part in order.

## Part 1: Fork, clone, branch, push

1. Click **Fork** (top right) to create your own copy.
2. Clone YOUR fork (not mine):
   ```bash
   git clone https://github.com/<your-username>/python-git-practice-lab.git
   cd python-git-practice-lab
   ```
3. Check your remote (you should see only `origin`):
   ```bash
   git remote -v
   ```
4. Create your branch. Use this exact name format:
   ```bash
   git switch -c feature/add-<your-username>
   ```
   Example: `feature/add-abel123`
5. Create the file `students/<your-username>.py`:
   ```python
   name = "Your Name"
   favorite_topic = "Functions"
   print(f"Hi, I am {name} and I like {favorite_topic}.")
   ```
6. Also add one new function to `03_functions.py` (for example `def subtract(a, b)`).
7. Check, stage, commit:
   ```bash
   git status
   git diff
   git add .
   git commit -m "Add my student file and subtract function"
   ```
8. Push your branch:
   ```bash
   git push -u origin feature/add-<your-username>
   ```

## Part 2: Merge on GitHub

1. Open YOUR fork on GitHub. Click **Compare & pull request**.
2. Make sure base repository is **your fork** and base is `main`.
3. Click **Create pull request**, then **Merge pull request**.
4. Click **Delete branch** on GitHub.

## Part 3: Sync your local machine

```bash
git switch main
git pull origin main
git branch -d feature/add-<your-username>
git log --oneline --graph
```

## Part 4: Create a conflict on purpose

Both edits must be on the SAME line, before you pull.

1. **On GitHub (web):** open `conflict_practice.py`, click the pencil icon, change
   `WELCOME_MESSAGE = "Welcome to the Git practice lab!"` to
   `WELCOME_MESSAGE = "Hello from GitHub!"`. Commit directly to `main`.
2. **On your laptop (do NOT pull yet):** open the same file and change that same line to
   `WELCOME_MESSAGE = "Hello from my laptop!"`. Then:
   ```bash
   git add conflict_practice.py
   git commit -m "Change welcome message locally"
   ```
3. Try to push. It will be rejected:
   ```bash
   git push origin main
   ```
4. Pull. The conflict happens now:
   ```bash
   git pull origin main
   ```
5. Open the file. You will see:
   ```
   <<<<<<< HEAD
   WELCOME_MESSAGE = "Hello from my laptop!"
   =======
   WELCOME_MESSAGE = "Hello from GitHub!"
   >>>>>>> <commit-id>
   ```
6. Resolve it by keeping one version or combining both, and **delete all three marker lines**
   (`<<<<<<<`, `=======`, `>>>>>>>`). For example:
   `WELCOME_MESSAGE = "Hello from GitHub and my laptop!"`
7. Run the file to confirm it works: `python conflict_practice.py`
8. Finish the merge:
   ```bash
   git add conflict_practice.py
   git commit -m "Resolve merge conflict in welcome message"
   git push origin main
   ```

## Part 5: Advanced challenges

1. **Stash:** edit a file, then run `git stash`, `git switch -c temp`, `git switch main`, `git stash pop`.
2. **Rebase vs merge:** create a branch, make 2 commits, then update it with `git rebase main`.
   Compare with `git log --oneline --graph`.
3. **Undo mistakes:** make a bad commit, then undo it safely with `git revert HEAD`.
   Compare with `git reset --soft HEAD~1` on a spare commit.
4. **Cherry-pick:** make a commit on a branch, then bring only that commit to `main`:
   `git cherry-pick <commit-id>`.
5. **Tag:** `git tag -a v1.0 -m "My finished lab"` then `git push origin v1.0`.

## Rules
- Never commit `__pycache__` or `notes.txt`.
- Write clear commit messages.
- Run each Python file before you commit.