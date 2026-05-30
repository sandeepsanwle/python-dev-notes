# 🌿 Git Commands Cheat Sheet

## Setup
```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git init
git clone <url>
```

## Basic Workflow
```bash
git status
git add <file>          # or: git add .
git commit -m "message"
git push origin main
git pull origin main
```

## Branching
```bash
git branch                      # list
git branch <name>               # create
git checkout <name>             # switch
git checkout -b <name>          # create + switch
git switch <name>               # modern switch
git merge <name>
git branch -d <name>            # delete
```

## Inspecting
```bash
git log --oneline --graph --all
git diff                        # unstaged changes
git diff --staged               # staged changes
git show <commit>
git blame <file>
```

## Undoing
```bash
git restore <file>              # discard unstaged changes
git restore --staged <file>     # unstage
git reset --soft HEAD~1         # undo commit, keep changes staged
git reset --hard HEAD~1         # ⚠️ discard commit + changes
git revert <commit>             # safe undo (new commit)
```

## Stash
```bash
git stash
git stash list
git stash pop
git stash drop
```

## Remotes
```bash
git remote -v
git remote add origin <url>
git fetch origin
git push -u origin main
```

## Tags
```bash
git tag v1.0.0
git push origin --tags
```

## Useful
```bash
git cherry-pick <commit>
git rebase main
git log --author="name"
.gitignore                      # list files to ignore
```

---

[⬅️ Back to Cheat Sheets](./README.md)
