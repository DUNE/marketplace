---
name: art-output-compare
description: Compare the output of two builds of an art/LArSoft job - before and after a refactor, a release bump, a compiler change or an art-to-Phlex extraction - product by product and row by row, with histogram overlays for people. Writes FHiCL wrappers so both builds write predictable files, flattens art products with PyROOT, and gives a verdict of IDENTICAL or DIFFERENT. Use when someone asks whether a change alters physics output, wants a regression check between two dunesw or LArSoft builds, or needs to validate that a refactor is a pure refactor. Not for comparing two different physics configurations on purpose.
---

# Compare art job output between two builds

A pure refactor must give **identical rows**. Histograms that agree are not enough: in one
DUNE test, a one-character change to a convergence test moved 7,000 of 140,000 downstream
hits to other wires, while most hit histograms stayed bin-for-bin identical. So the
row-by-row check is the verdict. The plots show people what a difference does to the
physics.

The scripts are in `scripts/` next to this file. They were copied unchanged from
[DUNE/art-to-phlex-agents](https://github.com/DUNE/art-to-phlex-agents) at `7a7e847`; send
fixes there first.

| Script | Step | Needs |
|---|---|---|
| `art_compare.py wrap` | write a FHiCL wrapper so each build writes `<prefix>_art.root` and `<prefix>_hist.root` | nothing extra |
| `art_physics.py flatten` | turn art products into a flat TTree, one row per object, keeping stored order | PyROOT with the experiment's dictionaries: run where `lar` runs |
| `art_physics.py compare` | histograms with ratio panels, KS and chi2, and the row-by-row check; writes PNGs, a PDF and `summary.md` | PyROOT |
| `art_compare.py diff` | quick leaf-by-leaf diff of **flat** trees (TFileService ntuples, or flatten output) | `uproot awkward numpy` in a virtual environment outside the repository |

Both scripts are in this skill's `scripts/` directory: `scripts/art_compare.py` and
`scripts/art_physics.py`. Run them with `python3`.

`art_compare.py diff` cannot read real art event files: uproot does not decode
`recob::Hit` or `art::Assns`. Use `art_physics.py` for art products.

## Steps

1. **Agree what is compared.** The same job, the same input file, the same number of events,
   and the same random seeds, built twice: the base and the change. Write down both builds
   and the input.
2. **Wrap the job** for each build:
   ```bash
   art_compare.py wrap <job>.fcl --prefix before -n 20 > before.fcl
   art_compare.py wrap <job>.fcl --prefix after  -n 20 > after.fcl
   ```
   Add `--set key=value` for each configuration you need to cover.
3. **Run both builds.** The human runs `lar -c before.fcl -s <input>` in the base
   environment and `lar -c after.fcl -s <input>` in the changed one. Builds and jobs take a
   long time and need the experiment's environment: write the commands and ask before you
   run them.
4. **Flatten the products** the change can affect, with the same `--branch`, `--field` and
   `--assns` arguments on both files:
   ```bash
   art_physics.py flatten after_art.root -o after_flat.root \
       --branch 'sp=recob::SpacePoints_spsolve__SPS.' \
       --field 'sp:x=o.position().X()' \
       --assns 'sphit=recob::Hitrecob::SpacePointvoidart::Assns_spsolve__SPS.'
   ```
   Use value accessors (`o.position().X()`), not methods that return raw pointers.
5. **Compare.**
   ```bash
   art_physics.py compare before_flat.root after_flat.root --out cmp/ --label before,after
   art_physics.py compare before_hist.root after_hist.root --tree <label>/<tree> --out cmp-hist/
   ```
   Exit status 0 means identical row by row.

## Before you trust IDENTICAL

- **Check the ranges** in `summary.md`. Identical garbage also compares as identical (a
  pointer read as an array gives values near 1e18 on both sides).
- **Check coverage.** Every configuration branch the change touches needs a run that
  exercises it. Rare combinations that no shipped configuration uses are where bugs hide.
  Name the combination for each run.
- **Run a positive control once.** A deliberately changed build must give DIFFERENT.
- **Compare in stored order.** Do not sort before comparing. `std::unordered_map` iteration
  order, association order and `put` order are behaviour.
- **Diff the logs too**, if messages are part of the behaviour you need to keep.

## Report

Give the two builds, the input, the configurations run, the verdict per product and per
configuration, and the path to `summary.md` and the PDF. Say what was not covered.
