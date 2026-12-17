# DUNE art-era repositories and their Phlex-era homes

Repository list checked against the GitHub API for the `DUNE` organization on 2026-10-04;
the descriptions on the
[DUNE Phlex project site](https://dune.github.io/dune-phlex-project/repositories.html) agree.
As of that date the Phlex-era repositories were placeholders with no substantive code.

*Adapted from DUNE/art-to-phlex-agents, `skills/art-phlex-extract/references/dune-repo-map.md`.*

DUNE is moving its Phlex-era code into new repositories, for example `dunecore` to
`dune-core`, with code review required from the start. The split is by subsystem, not one to
one: one art-era repository maps to several new ones, and the choice depends on what the
code does and which detector it serves. **DUNE has not published a file-by-file mapping.**
The table below is a guide. DUNE software management and the Phlex Adoption WG decide where
code actually goes.

## Dependency rule

An algorithm in a subsystem repository may depend on `dune-core`, `dune-obj`,
`dune-geo-utils` and `dune-utils`, not on another subsystem repository. If it needs one, say
so as a blocker. Every header it includes from a DUNE art-era repository must exist in a
Phlex-era repository before the algorithm can move.

LArSoft code is not DUNE code. For a LArSoft module, record the target as "LArSoft
(upstream)" and note which DUNE jobs use it.

## Mapping guide

| Art-era repository | Phlex-era home(s) | How to choose |
|---|---|---|
| `dunecore` | `dune-core`; `dune-geo-utils` for geometry, channel maps and wire readout; `dune-utils` for general utilities | by what the code is, not where it sits today |
| data product packages (for example `duneanaobj`, data products inside `dunecore`) | `dune-obj` | data product definitions only |
| `dunereco` | `dune-fd-reco`; `dune-nd-reco` for ND code; `dune-pd-hd`, `dune-pd-vd`, `dune-pd-sp` when only one protoDUNE uses it | which detectors' production jobs run it (`dunesw` FHiCL) |
| `duneprototypes` | `dune-pd-hd`, `dune-pd-vd`, `dune-pd-sp`, `dune-iceberg` | the prototype the code serves |
| `dunesim` | `dune-fd-sim`; `dune-nd-sim` | detector |
| `duneopdet` | `dune-op-det` | |
| `dunecalib` | `dune-calib` | |
| `duneana` | `dune-fd-ana`; `dune-nd-ana` | detector |
| `dunedataprep` | `dune-fd-hd`, `dune-fd-vd` for detector-specific preparation; `dune-core` for shared tools | open question |
| `dunendlar` | `dune-nd-lar` | |
| trigger code | `dune-trigger` | |
| `duneexamples` | `dune-examples` | |
| HD- or VD-specific detector code | `dune-fd-hd`, `dune-fd-vd` | |
| SAND, TMS | `dune-sand`, `dune-tms-phlex` | |

Rows marked "open question", and any module whose production jobs span far detector and
protoDUNE, go to the human with the candidates.

A module that more than one protoDUNE runs, and no far detector job, has no agreed home yet.
Record it as `ambiguous: dune-pd-hd / dune-pd-vd` (list the prototypes whose jobs run it) and
do not pick one.

## How to find which detectors use a module

Grep the production configurations for the module's prolog names and list the jobs by
detector: `dunesw/fcl/dunefd/` (far detector), `dunesw/fcl/protodunehd/`,
`dunesw/fcl/protodunevd/`, `dunesw/fcl/protodune/` (protoDUNE-SP), and the ND directories.
A module used by both far detector and protoDUNE jobs usually belongs with the far detector
code, with the protoDUNE configuration in the protoDUNE repository; say so as a candidate,
not a decision.
