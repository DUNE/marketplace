# build

Building DUNE and LArSoft packages.

```text
/plugin install build@dune
```

| Component | Type | What it does |
|---|---|---|
| `spack-mpd` | skill | Develop a package against a released environment with Spack and MPD on AL9: setup, build, resume, and a symptom table |

`spack-mpd` follows the public
[MPD on AL9 runbook](https://dune.github.io/dune-spack-project/mpd-al9-runbook/). When the
runbook changes, update the skill to match.

Open questions that affect the skill, tracked on
[DUNE/dune-spack-project#9](https://github.com/DUNE/dune-spack-project/issues/9):

- Which `fnal_art` recipe commit built each release environment. It is not recorded with
  the environment, so users have to ask.
- Whether `-d cetmodules@3` is still required.
- The `dune*` recipe layer is unpinned, so `dunecore` and friends may build from source.

Owner: to be assigned (a natural fit is whoever maintains the dune-spack-project runbook).
