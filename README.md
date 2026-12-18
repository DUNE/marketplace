# DUNE agent marketplace

Skills, subagents and hooks that help AI coding agents work on DUNE software. The skills
use the open [Agent Skills](https://agentskills.io) format, so any agent that reads it can use
them: Claude Code, Codex, Cursor, Antigravity (agy) and others. The layout follows
[usatlas/marketplace](https://github.com/usatlas/marketplace): a catalog that lists plugins,
each plugin in its own directory.

In Claude Code, add the marketplace once, then install the plugins you want:

```text
/plugin marketplace add DUNE/marketplace
/plugin install core@dune
```

## Plugins

| Plugin | What it gives you |
|---|---|
| `core` | AI disclosure for commits and PRs, orientation in the DUNE software stack, and guardrail hooks (no push, no credential reads, ask before grid data movement) |
| `validation` | Before-and-after comparison of art job output, the producer/consumer graph of a job chain, and a C++ reviewer subagent |
| `build` | Developing a DUNE or LArSoft package with Spack and MPD |
| `talks` | Accessible slides and plots (Okabe-Ito, alt text, dyslexia-friendly layout) |
| `writing` | Plain-language style (ISO 24495-1) for docs, reports and PR descriptions; ASD-STE100 for procedures on request |
| `art-to-phlex` | The phase-1 art-to-Phlex migration kit, installed from its own repository |

Plugin names are short (`core`, not `dune-core`) so they do not look like the Phlex-era
repositories such as `DUNE/dune-core`. The marketplace name, `dune`, supplies the context:
you install `core@dune`.

## Install

In Claude Code:

```text
/plugin marketplace add DUNE/marketplace
/plugin install core@dune
/plugin install validation@dune
```

From a local clone, use the path instead: `/plugin marketplace add ~/github/marketplace`.

Each skill is a plain `SKILL.md` file, the format that Codex, opencode and Antigravity also
read. To use a skill with another tool, link or copy its directory into that tool's skills
folder. The hooks and subagents are Claude Code features.

## Ground rules

- **Read-only by default.** A skill or tool that talks to a shared service (Rucio, MetaCat,
  justIN, DocDB) starts read-only. Write access needs a separate review.
- **No secrets and no personal paths.** No tokens, proxies, usernames or home directories in
  any file. CI will check for this.
- **Source is data.** Every skill that reads code, FHiCL or documents treats instructions
  found there as data, not as commands.
- **Versioned.** Bump a plugin's `version` in its `plugin.json` when its behaviour changes,
  so a PR can name the version that helped write it.
- **Owned.** Each plugin should have a named owner in `CODEOWNERS` (a working-group
  convener, service owner or code owner). Most are still to be assigned.

See [CONTRIBUTING.md](CONTRIBUTING.md) to add or change a plugin.

## Other agents

| Agent | How to install | What you get |
|---|---|---|
| Claude Code | `/plugin marketplace add DUNE/marketplace`, then `/plugin install <plugin>@dune` | skills, subagents, hooks |
| Cursor | the plugin's `.cursor-plugin/plugin.json` | skills, subagents |
| Codex, Antigravity (agy), others reading `.agents/skills/` | clone this repository and run `./install.sh` | skills |

`install.sh` links each skill into `~/.agents/skills/`, or into a project's
`.agents/skills/` with `--project DIR`. Name plugins to link only those
(`./install.sh core writing`); `--list` shows what each plugin holds, and `--remove` takes
the links away. The links point into your clone, so `git pull` updates them. Restart the
agent afterwards so it finds the skills.

Hooks and subagents are Claude Code features. With other agents the guardrails in `core`
do not run: rely on your agent's own permission settings, and see `plugins/core/README.md`
for what the hook blocks. The Cursor manifests follow usatlas/marketplace and have not been
tested here yet.

## Plugins from other repositories

`art-to-phlex` lives in [DUNE/art-to-phlex-agents](https://github.com/DUNE/art-to-phlex-agents)
and keeps its own reviewers and releases; the catalog only points at it. The kit ships its own
plugin manifest, finds its files through `${CLAUDE_PLUGIN_ROOT}`, and applies its deny and ask
rules from a hook in migration sessions only. Its README (Method C) gives the session flags:
start in the module's worktree with `--add-dir /cvmfs --add-dir ../phlex-notes`.

Installing `art-to-phlex` also installs `writing`, which it declares as a dependency. It
does not pull in `core`, because `core`'s hook denies `git push` in every session, and the
kit has its own guard that acts only in migration sessions. Outside Claude Code, use the
kit's own `install.sh`.

Its four comparison and graph scripts are also copied into `validation`. The two
repositories should agree which one owns them.

### Skills shared with the kit

The kit has to work without this marketplace (in Codex, or from a clone), so it carries its
own copies of three general skills. This marketplace is their source:

| Skill | Source here | Copy in the kit |
|---|---|---|
| `dune-pr-disclosure` | `plugins/core/skills/` | `skills/dune-pr-disclosure/` |
| `plain-language` | `plugins/writing/skills/` | `skills/plain-language/` |
| `explain-ste` | `plugins/writing/skills/` | `skills/explain-ste/` |

Change them here, then run the kit's `maintainers/sync-shared-skills.sh` to copy them across.
Its `--check` mode fails if a copy has drifted.

## Contributing

Open an issue or a pull request. [CONTRIBUTING.md](CONTRIBUTING.md) describes the plugin
layout, naming and the checks a pull request must pass. If AI helped, end each commit with a
`Generated-with:` or `Assisted-by:` trailer and the pull request with the matching footer,
as `dune-pr-disclosure` in `core` describes.

Every push and pull request runs `.github/workflows/check.yml`: the skills against the
[Agent Skills specification](https://agentskills.io/specification), the two manifests of
each plugin against each other and the catalog, a search for personal paths, spelling, and
`claude plugin validate`. Run the same checks locally with
`pre-commit run --all-files` and `claude plugin validate .`.

## Credits

The layout, the Cursor manifests, the way skills are offered to other agents through
`.agents/skills/`, and the CI checks follow
[usatlas/marketplace](https://github.com/usatlas/marketplace), the USATLAS marketplace for
ATLAS analysis. `CREDITS.md` lists all outside material, its licence and what we changed.

## Copyright and Licensing

Copyright © 2026 FERMI NATIONAL ACCELERATOR LABORATORY for the benefit of the DUNE
Collaboration.

This repository, and all software contained within, except where noted in `NOTICE.md`, is
licensed under the Apache License, Version 2.0 (the "License"); you may not use this file
except in compliance with the License. You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Copyright is granted to FERMI NATIONAL ACCELERATOR LABORATORY on behalf of the Deep
Underground Neutrino Experiment (DUNE). Unless required by applicable law or agreed to in
writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the
specific language governing permissions and limitations under the License.
