# validation

Tools to check that a change to art or LArSoft code does what it should, and nothing else.

```text
/plugin install validation@dune
```

| Component | Type | What it does |
|---|---|---|
| `art-output-compare` | skill | Before-and-after comparison of a job's output between two builds: row by row for the verdict, histograms for people |
| `art-workflow-graph` | skill | Who reads which product in a job chain, wiring checks and diffs; a module's framework-visible contract from its source |
| `cpp-reviewer` | subagent | Read-only C++ review of a diff, including art traps (null `art::Ptr`, product and association order) |

These came out of the art-to-Phlex migration work but are not specific to it. Use them for
release validation, refactors, compiler or dependency bumps, or when you need to know what
reads a product before you rename it.

## Requirements

- Python 3 for everything.
- `art_physics.py` needs PyROOT with the experiment's dictionaries: run it where `lar` runs
  (a set-up dunesw environment or container).
- `art_compare.py diff` needs `uproot`, `awkward` and `numpy`. Install them in a virtual
  environment outside your repository, for example `~/venvs/art-validation`.

## Where the scripts come from

The four scripts are copies of the ones in
[DUNE/art-to-phlex-agents](https://github.com/DUNE/art-to-phlex-agents)
(`skills/art-phlex-extract/scripts/`) at commit `7a7e847`, unchanged. Fix them there first,
then copy them here. Before this moves to the `DUNE` organization, the two repositories need
to agree which one owns the scripts.

Owner: to be assigned.
