#!/usr/bin/env bash
# Link this marketplace's skills for agents that read the Agent Skills format from
# .agents/skills/ (Codex, Antigravity, Gemini CLI and others). Claude Code users install
# the plugins with /plugin instead; see README.md.
#
#   ./install.sh [--project DIR] [--force] [PLUGIN ...]     link skills
#   ./install.sh [--project DIR] --remove [PLUGIN ...]      remove those links
#   ./install.sh --list                                     list plugins and their skills
#
# Without PLUGIN, every plugin in plugins/ is used. Skills are linked one by one as
# <target>/<skill>, where <target> is ~/.agents/skills, or DIR/.agents/skills with --project.
# The links point into this clone, so `git pull` here updates them.
# Hooks and subagents are Claude Code features and are not installed; see README.md.
# An existing file at a link path stops the script unless it is already a link into this
# clone; --force replaces it.
set -euo pipefail
shopt -s nullglob

here="$(CDPATH='' cd -- "$(dirname -- "$(readlink -f -- "${BASH_SOURCE[0]}")")" >/dev/null && pwd -P)"
target="$HOME/.agents/skills"
force=0 remove=0 list=0
plugins=()

while (( $# )); do
  case "$1" in
    --project) target="$(CDPATH='' cd -- "${2:?--project needs a directory}" >/dev/null && pwd -P)/.agents/skills"; shift 2 ;;
    --force) force=1; shift ;;
    --remove) remove=1; shift ;;
    --list) list=1; shift ;;
    -h|--help) sed -n '2,16p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 0 ;;
    -*) echo "install.sh: unknown option $1" >&2; exit 2 ;;
    *) plugins+=("$1"); shift ;;
  esac
done

if (( ${#plugins[@]} == 0 )); then
  for dir in "$here"/plugins/*/; do plugins+=("$(basename -- "$dir")"); done
fi

if (( list )); then
  for plugin in "${plugins[@]}"; do
    skills=("$here/plugins/$plugin"/skills/*/)
    names=()
    for s in "${skills[@]}"; do names+=("$(basename -- "$s")"); done
    printf '%-12s %s\n' "$plugin" "${names[*]:-(no skills)}"
  done
  exit 0
fi

mkdir -p -- "$target"
for plugin in "${plugins[@]}"; do
  if [[ ! -d "$here/plugins/$plugin" ]]; then
    echo "install.sh: no plugin named $plugin (see --list)" >&2
    exit 2
  fi
  for skill in "$here/plugins/$plugin"/skills/*/; do
    skill="${skill%/}"
    link="$target/$(basename -- "$skill")"
    if (( remove )); then
      if [[ -L "$link" && "$(readlink -f -- "$link")" == "$skill" ]]; then
        rm -- "$link"
        echo "removed  $link"
      fi
      continue
    fi
    if [[ -L "$link" && "$(readlink -f -- "$link")" == "$skill" ]]; then
      echo "present  $link"
      continue
    fi
    if [[ -e "$link" || -L "$link" ]]; then
      if (( ! force )); then
        echo "install.sh: $link exists and is not a link into this clone; use --force" >&2
        exit 1
      fi
      rm -rf -- "$link"
    fi
    ln -s -- "$skill" "$link"
    echo "linked   $link -> $skill"
  done
done
