# core

The DUNE basics. Install this one first:

```text
/plugin install core@dune
```

| Component | Type | What it does |
|---|---|---|
| `dune-pr-disclosure` | skill | `Generated-with:` / `Assisted-by:` commit trailers and the matching 🤖 PR footer, from the draft DUNE AI usage policy |
| `dune-software-context` | skill | Which repository holds what, where released source sits on CVMFS, how to read the release's versions, and the Phlex-era repository map |
| guardrails | PreToolUse hook | Denies `git push`, credential reads and grid deletions; asks before grid copies, job submission and remote shells |

## Guardrails

`hooks/guard.py` checks every Bash command and every file path before the tool runs.

| Decision | Covers |
|---|---|
| deny | `git push`, `git send-email`; reading `~/.ssh`, `~/.globus`, `~/.netrc`, X.509 proxies, Kerberos caches and htgettoken bearer tokens; `gfal-rm`, `ifdh rm`, `rucio erase`/`delete`/`delete-rule` |
| ask | `xrdcp`, `gfal-copy`, `ifdh cp`/`mv`, `rucio upload`/`add-rule`, `jobsub_submit`, justIN workflow submission, `ssh`, `scp`, `sftp`, `rsync` |

Everything else follows your own permission settings. The hook splits commands with simple
shell parsing, so it stops mistakes, not a determined attempt to get around it. It needs
`python3`.

Do not run agents on shared interactive machines (the GPVMs) until DUNE has agreed how to
sandbox them. Run them on your own machine or in a container.

## Status

`dune-pr-disclosure` follows the AI usage policy **draft** from the September 2026
collaboration meeting. Update it when the policy is adopted.

Owner: to be assigned.
