# Contributing

## Layout of a plugin

```text
plugins/<name>/
├── .claude-plugin/plugin.json   # name, version, description (Claude Code)
├── .cursor-plugin/plugin.json   # the same, plus "skills" and "agents" paths (Cursor)
├── README.md                    # what it does, who owns it, what it needs
├── skills/<skill>/SKILL.md      # one directory per skill; scripts/ and references/ beside it
├── agents/<agent>.md            # subagents (optional)
└── hooks/hooks.json             # hooks (optional)
```

Add the plugin to `.claude-plugin/marketplace.json`. A plugin that lives in its own
repository is listed with a `github` source instead of a directory here (see `art-to-phlex`).

## Naming

- Plugin names are one plain word (`core`, `validation`, `build`). Do not prefix them with
  `dune-`: the marketplace is already called `dune`, and `dune-*` names clash with the
  Phlex-era repositories.
- Skill names carry the domain (`dune-software-context`, `art-output-compare`,
  `spack-mpd`), because the agent sees them without the plugin name.

## Before you open a pull request

1. `claude plugin validate plugins/<name>` passes, and so does
   `claude plugin validate .` for the catalog.
2. No personal paths or identifiers: `git grep -n -E '/home/|/Users/|/exp/dune/data/users/'`
   finds nothing.
3. The skill's `description` says when to use it and when not to. Agents choose skills from
   that one field.
4. Scripts copied from another repository say where they came from and at which commit, so
   fixes go to the source first.
5. You bumped the plugin's `version` in both `.claude-plugin/plugin.json` and
   `.cursor-plugin/plugin.json`, and they still agree.
6. If you changed a skill the art-to-Phlex kit also carries (see the README), sync the kit's
   copy in the same week.
7. A new plugin adds a line for `/plugins/<name>/` to `.github/CODEOWNERS`, naming you as
   its owner.

## Review

Changes reach `main` only through a pull request. CI must pass, and the code owner of the
files you touched (`.github/CODEOWNERS`) must approve.
