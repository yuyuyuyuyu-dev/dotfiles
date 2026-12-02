# claude-gh-admission-hook

[![claude-gh-admission-hook specs](https://github.com/yuyuyuyuyu-dev/dotfiles/actions/workflows/claude-gh-admission-hook-specs.yml/badge.svg)](https://github.com/yuyuyuyuyu-dev/dotfiles/actions/workflows/claude-gh-admission-hook-specs.yml)

A hook that restricts how Claude Code reaches GitHub.

## Table of contents

- [Why it was made](#why-it-was-made)
- [What it does](#what-it-does)
- [How to use](#how-to-use)
- [License](#license)

## Why it was made

Claude Code now starts in auto mode by default, and I no longer expect to prevent every unintended change to my local files. So I decided to accept that risk locally, and to defend the remote side properly instead.

Online storage is not reachable from my command line, so it was never a problem for me. The only problem left was GitHub access through the `gh` command. That is why I wrote this hook.

## What it does

This is a hook you register in `~/.claude/settings.json`. It keeps GitHub access through the `gh` command read-only, and asks you before the few writes it allows: creating a draft pull request, editing a draft pull request, creating a draft release, and editing a draft release. A pull request may only be created or edited in a repository you own, so one sent to the repository a fork was made from is denied. Pushing to a non-default branch is allowed, because a pull request needs one, but a forced push, such as one after amending a commit, asks you first, and a push that sends an empty commit is denied.

Creating a tag is denied as well, because a tag can start a release workflow without me. (Stopping only the push turned out to be hard, so I stopped the creation instead.)

It also denies writes sent straight to the GitHub API with `curl` or `wget`, including the ones that carry a token taken from `gh`.

## How to use

### Requirements

- [kotlinstall](https://github.com/yuyuyuyuyu-dev/kotlinstall)

### Install the hook

```bash
kotlinstall install https://github.com/yuyuyuyuyu-dev/dotfiles.git --subdirectory=claude-gh-admission-hook
```

### Register the hook

After installing it, register it in `~/.claude/settings.json` as a `PreToolUse` hook. Asking Claude Code to do that is probably the easiest way, since it appears to carry documentation on the current structure of the file.

## License

[MIT](../LICENSE)
