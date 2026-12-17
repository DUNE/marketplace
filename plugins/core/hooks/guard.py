#!/usr/bin/env python3
"""PreToolUse guardrails for DUNE work.

Reads the hook event as JSON on stdin and prints a permission decision:

  deny  git push and send-email; reading credentials (SSH keys, grid certificates, X.509
        proxies, Kerberos caches, bearer tokens, .netrc); deleting grid data.
  ask   copying data to or from grid storage, submitting grid jobs, ssh/scp/rsync.

Anything else is left to the user's own permission settings. This is a seatbelt, not a
sandbox: it parses commands with simple shell splitting, so a determined command can get
past it. It is meant to stop mistakes, not attacks.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import sys

sys.dont_write_bytecode = True

CREDENTIAL_PATTERNS = [
    r"(^|/)\.ssh(/|$)",
    r"(^|/)\.globus(/|$)",
    r"(^|/)\.netrc$",
    r"(^|/)x509up_[^/]*$",
    r"(^|/)krb5cc_[^/]*$",
    r"(^|/)bt_u?\d+[^/]*$",  # htgettoken bearer tokens, /run/user/<uid>/bt_u<uid>
    r"(^|/)\.config/htgettoken(/|$)",
]
CREDENTIAL_RE = re.compile("|".join(CREDENTIAL_PATTERNS))

# command -> (decision, reason). Subcommand rules are below.
COMMANDS = {
    "gfal-rm": ("deny", "deletes grid data"),
    "ssh": ("ask", "opens a remote shell"),
    "scp": ("ask", "copies files to or from another host"),
    "sftp": ("ask", "copies files to or from another host"),
    "rsync": ("ask", "copies files, possibly to another host"),
    "xrdcp": ("ask", "moves data to or from grid storage"),
    "gfal-copy": ("ask", "moves data to or from grid storage"),
    "jobsub_submit": ("ask", "submits grid jobs"),
}
SUBCOMMANDS = {
    "ifdh": {"rm": ("deny", "deletes grid data"), "cp": ("ask", "moves grid data"),
             "mv": ("ask", "moves grid data")},
    "rucio": {"erase": ("deny", "deletes grid data"),
              "delete": ("deny", "deletes grid data"),
              "upload": ("ask", "writes to Rucio"),
              "add-rule": ("ask", "creates a Rucio replication rule"),
              "delete-rule": ("deny", "deletes a Rucio replication rule")},
    "justin": {"submit-workflow": ("ask", "submits a justIN workflow"),
               "simple-workflow": ("ask", "submits a justIN workflow")},
}
WRAPPERS = {"sudo", "env", "command", "nice", "nohup", "time", "exec", "xargs"}
GIT_OPTS_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace"}
SPLIT_RE = re.compile(r"&&|\|\||[;|&\n]|\$\(|`|\(|\)")


def decide(decision: str, reason: str) -> None:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": f"DUNE guardrail: {reason}.",
    }}))
    sys.exit(0)


def words(segment: str) -> list[str]:
    try:
        return shlex.split(segment, comments=True)
    except ValueError:
        return segment.split()


def strip_prefix(argv: list[str]) -> list[str]:
    """Drop VAR=value assignments and wrapper commands such as sudo or env."""
    i = 0
    while i < len(argv):
        w = argv[i]
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", w):
            i += 1
        elif os.path.basename(w) in WRAPPERS:
            i += 1
            while i < len(argv) and argv[i].startswith("-"):
                i += 1
        else:
            break
    return argv[i:]


def git_subcommand(args: list[str]) -> str | None:
    i = 0
    while i < len(args):
        a = args[i]
        if a in GIT_OPTS_WITH_VALUE:
            i += 2
        elif a.startswith("-"):
            i += 1
        else:
            return a
    return None


def check_bash(command: str) -> None:
    for segment in SPLIT_RE.split(command):
        argv = strip_prefix(words(segment))
        if not argv:
            continue
        for w in argv:
            if CREDENTIAL_RE.search(os.path.expanduser(w)):
                decide("deny", f"the command touches a credential file ({w})")
        cmd = os.path.basename(argv[0])
        if cmd == "git":
            sub = git_subcommand(argv[1:])
            if sub in {"push", "send-email"}:
                decide("deny", f"git {sub} publishes work; the human pushes")
            continue
        if cmd in COMMANDS:
            decide(*COMMANDS[cmd])
        if cmd in SUBCOMMANDS:
            sub = next((a for a in argv[1:] if not a.startswith("-")), None)
            if sub in SUBCOMMANDS[cmd]:
                decide(*SUBCOMMANDS[cmd][sub])


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        sys.exit(0)
    tool = event.get("tool_name", "")
    tool_input = event.get("tool_input") or {}
    if tool == "Bash":
        check_bash(tool_input.get("command", ""))
    elif tool in {"Read", "Edit", "Write", "NotebookEdit"}:
        path = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
        if CREDENTIAL_RE.search(os.path.expanduser(path)):
            decide("deny", f"{path} holds credentials")
    elif tool in {"Grep", "Glob"}:
        path = tool_input.get("path") or ""
        if CREDENTIAL_RE.search(os.path.expanduser(path)):
            decide("deny", f"{path} holds credentials")
    sys.exit(0)


if __name__ == "__main__":
    main()
