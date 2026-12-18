# Credits and third-party material

Everything here is written for DUNE unless this table says otherwise. Each row says where
the material came from, under what licence, and what we did with it. The full licence text
sits next to the material, in the file named in the last column, so it travels with the
skill however it is installed.

| Path | Source | Licence | What we did | Licence text |
| --- | --- | --- | --- | --- |
| `writing/plain-language` | [iso-24495-skill](https://github.com/danyuchn/iso-24495-skill) v0.1.0 (`113656b`), Dustin Yuchen Teng | MIT | Adapted the precision rule, the order of the principles, the actionability techniques, the self-check and the before/after table; the rest written for DUNE | `plugins/writing/skills/plain-language/references/NOTICE.md` |
| `validation/*/scripts/`, `core/dune-software-context/references/` | [DUNE/art-to-phlex-agents](https://github.com/DUNE/art-to-phlex-agents) | Apache-2.0 (same as this repo) | Copied; the kit keeps synced copies of the shared skills | none needed |
| `.pre-commit-config.yaml`, `.github/dependabot.yml` | [usatlas/marketplace](https://github.com/usatlas/marketplace) | MIT | Adapted: our hook list, comments and the manifest check are ours | `NOTICE.md` |

The layout, the Cursor manifests, offering skills to other agents through `.agents/skills/`,
and the CI checks follow usatlas/marketplace. The way this file is laid out follows
[cms-ml/marketplace](https://github.com/cms-ml/marketplace).

## Adding a row

When you adapt outside material, add a row here in the same PR, and put the upstream
licence text and a short "what was kept, what changed" note in the skill's
`references/NOTICE.md`. Record the upstream commit you copied from, so later upstream
fixes can be checked.
