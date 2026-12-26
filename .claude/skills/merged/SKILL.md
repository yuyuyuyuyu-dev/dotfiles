---
name: merged
description: Clean up after the user has merged a pull request by deleting every branch and worktree that is no longer needed.
disable-model-invocation: true
---

The user has merged the pull request of this session.
Delete every local branch and worktree of this repository that is no longer needed.

## Steps

1. Confirm with `gh` that the pull request of this session is merged. If it is not, stop and tell the user.
2. Run `git fetch --prune`, then bring the default branch up to date in the main checkout with a fast-forward only. If the main checkout is on a branch that is to be deleted, switch it to the default branch first.
3. List all worktrees and local branches, and sort each into "delete" or "keep" by the rules below.
4. Remove the worktrees to delete, then the branches. Leave the worktree this session runs in until last, and remove it from the main checkout.
5. Report what was deleted, and what was kept and why. Include branches that are still on the remote, but do not delete them.

## What to delete

Delete a branch only if one of these is true:

- It has a merged pull request, and the head commit of that pull request contains every commit of the branch. A squash merge makes `git branch -d` fail, so use `git branch -D` once this is confirmed.
- It has no pull request and no worktree, and the default branch contains every commit of it.

Delete a worktree only if its branch is to be deleted, or if it has a detached HEAD that the default branch contains.

## What to keep

These win over the rules above:

- the default branch and the main checkout
- a worktree with uncommitted or untracked files, and its branch
- a worktree that is locked or that another session is using, and its branch
- anything whose state cannot be confirmed

Never pass `--force` to `git worktree remove`.
