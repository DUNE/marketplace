# DUNE agent marketplace

Skills, subagents and hooks that help AI coding agents work on DUNE software. It follows
the layout of [usatlas/marketplace](https://github.com/usatlas/marketplace): a catalog that
lists plugins, each plugin in its own directory.

> **Status: draft.** This is a proposal for DUNE software and computing to discuss. Nothing
> here is adopted collaboration policy, and plugin owners are not assigned yet.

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

Each skill is a plain `SKILL.md` file, the format that Codex, opencode and Gemini CLI also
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
- **Owned.** Each plugin will have a named owner in `CODEOWNERS` (a working-group convener,
  service owner or code owner) before this moves to the `DUNE` organization.

See [CONTRIBUTING.md](CONTRIBUTING.md) to add or change a plugin.

## Plugins from other repositories

`art-to-phlex` lives in [DUNE/art-to-phlex-agents](https://github.com/DUNE/art-to-phlex-agents)
and keeps its own reviewers and releases; the catalog only points at it. The kit ships its own
plugin manifest, finds its files through `${CLAUDE_PLUGIN_ROOT}`, and applies its deny and ask
rules from a hook in migration sessions only. Its README (Method C) gives the session flags:
start in the module's worktree with `--add-dir /cvmfs --add-dir ../phlex-notes`.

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

## License

Apache-2.0. See [LICENSE](LICENSE).
