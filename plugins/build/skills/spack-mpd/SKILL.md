---
name: spack-mpd
description: Develop a DUNE or LArSoft package against a released environment with Spack and MPD (spack-mpd) on AL9 - subspack from the right CVMFS parent, pin the recipe repository to the release's commit, create the project with --require-reuse, check out at the release tag, concretize, build, and resume after a break - and diagnose the usual failures (gcc-runtime in the install list, versions one patch ahead, Missing dependency not in database, stale spack.lock, ninja build.ninja errors). Use whenever someone builds, rebuilds or debugs a local DUNE/LArSoft package build with spack mpd, or asks why MPD is rebuilding the whole stack. Not for UPS/mrb builds or for writing Spack recipes.
---

# Develop a DUNE package with Spack and MPD

MPD ("multi-package development", `spack mpd`) builds the packages you check out against an
installed release, and reuses everything else from CVMFS. When it is set up right, only your
packages build. When it is wrong, it tries to rebuild the stack, or it silently builds
against the wrong versions.

This skill follows the public
[MPD on AL9 runbook](https://dune.github.io/dune-spack-project/mpd-al9-runbook/) on the
dune-spack-project site. Questions and reports go to
[DUNE/dune-spack-project#9](https://github.com/DUNE/dune-spack-project/issues/9).

## Before you start

- **Ask before running builds.** A concretize plus first build of one package takes 30
  minutes or more. Write the commands; run them only if the user says so.
- **Do not run agents on the GPVMs** unless DUNE has agreed a sandbox there. On a GPVM, give
  the user the commands to run themselves.
- You need the release environment name (for example
  `dunesw-10_22_00d01-justin-01_06_04-prototype`), the package (`dunereco`), the tag to start
  from (`v10_22_00d01`), and the `fnal_art` recipe commit the release was built with. If the
  user does not know the commit, say so: it is not published with the environment yet. Ask on
  dune-spack-project#9.

## The five rules

Each makes every later step look broken until it is right.

1. **Create the subspack from `v1.1.1/setup-env.sh`.** The packages behind the `-prototype`
   environments live under `v1.1.1/opt/spack`. A subspack from the top-level script reuses
   nothing and tries to build gcc-runtime.
2. **Check the `fnal_art` recipe repo out at the release's commit.** Newer recipes describe
   a dependency graph the installed tree does not contain.
3. **Always pass `--require-reuse`** to `spack mpd n -E` (MPD 0.4 and later). Without it,
   MPD 0.4.1 matched 81 of 308 specs to the release and built `dunecore` at the wrong
   version; with it, 319 of 319. Also remove any site or user `concretizer:reuse:from`
   setting, which Spack merges into the project's reuse pool.
4. **Do not pin versions by hand.** `require: ["@=..."]` taken from `spack find` names the
   newest installed version, not the one the environment uses, and shifts every downstream
   hash.
5. **Force the step you changed.** `refresh -f` after any configuration change;
   `build --clean` after anything that affects configure, including adding a source file
   (`art_make` globs at configure time).

## Steps

Set the variables once. Use a **new** instance directory for a clean run: instances are
cheap and stale state is what costs hours.

```bash
INST=<a directory with space, not $HOME on a GPVM>/mpd1
PROJ=<project-name>
ENVNAME=<release environment>
TAG=<release tag of the package>
PKG=<package>
RECIPE_COMMIT=<fnal_art commit for this release>
```

### 1. Subspack from the right parent

```bash
source /cvmfs/dune.opensciencegrid.org/spack/v1.1.1/setup-env.sh
echo "ROOT=$SPACK_ROOT"   # must contain /v1.1.1/
echo "ENV=[$SPACK_ENV]"   # must be empty, or subspack writes onto read-only CVMFS
mkdir -p "$INST" && cd "$INST"
spack subspack --with-padding "$PWD/spack"
source spack/setup-env.sh
echo "ROOT=$SPACK_ROOT"   # must now be $INST/spack
```

### 2. Check the environment resolves, then init MPD

```bash
spack env list | grep -F "$ENVNAME"    # must print
spack env deactivate 2>/dev/null
spack mpd init
```

Environment names are instance-local: newer environments on CVMFS whose packages are not
installed under v1.1.1 are not usable here.

### 3. Pin the recipe repo

```bash
R=$(spack repo list | awk '/fnal_art/{print $NF}')
git -C "$R" log -1 --format='%H %cd'   # record, so you can go back
git -C "$R" fetch --all
git -C "$R" checkout "$RECIPE_COMMIT"
spack config get packages | grep -c require   # expect no hand pins
```

If the repo path is under `/cvmfs`, it is read-only: clone it, check out the commit, and
`spack repo add` it ahead of the CVMFS copy.

**Never pipe Spack into `head` or `grep -m1`.** They close the pipe early and Spack dies with
`BrokenPipeError`, often mid-fetch. Redirect to a file first: `spack spec larsim > spec.log
2>&1`.

### 4. Project and source

```bash
spack mpd n -C gcc@12.5.0 -T "$INST/$PROJ" -E "$ENVNAME" -d cetmodules@3 --require-reuse
spack mpd git-clone "$PKG"
cd "$INST/$PROJ/srcs/$PKG"
git fetch --tags
git checkout -b <work-branch> "$TAG"   # git-clone lands on develop
git describe --tags                     # must print exactly $TAG
cd "$INST"
```

- Keep `-d cetmodules@3` until it is shown not to be needed: cetmodules 4 removed CMake
  functions that legacy packages still call. `-d` is stored in the project configuration.
- To choose which packages to check out beyond your own, use
  `spack dependents --transient <top-package>`, not guesses from `spack find`.

### 5. Concretize, and read the log

```bash
spack mpd refresh -f generator=ninja 2>&1 | tee refresh.log
```

Read the reuse list before you go on. In a correct run, LArSoft, art, Geant4 and ROOT are
reused from `/cvmfs/.../v1.1.1/opt/spack/`, and only your packages (and possibly a few
`dune*` packages whose recipes come from a different, unpinned repo) build from source.

MPD asks for a core count and stores it in the project configuration; `-j` on `build` does
not override it.

### 6. Build

```bash
spack mpd build --clean -j<N> 2>&1 | tee build.log
```

- `--clean` on the first build and after adding a source file.
- Deprecation warnings from cetmodules are normal. `-Werror` is on, so anything that stops
  the build is real.
- There is no "build complete" message, and under `tee` MPD's banners print **after** the
  ninja output. Confirm with `ninja -C "$INST/$PROJ/build"`: `ninja: no work to do.` means
  every target is current.

Then:

```bash
spack mpd select -p "$PROJ"
lar --print-available module | grep -i <ModuleName>
```

### 7. Resume after a break

```bash
source "$INST/spack/setup-env.sh"   # the instance's script, not the CVMFS one
spack mpd list
spack mpd select -p "$PROJ"
```

`refresh` and `build` refuse to run with no project selected, and selection does not carry
across instances.

## When something looks broken

| Symptom | Cause | Fix |
|---|---|---|
| `gcc-runtime@12.5.0` in the install list | subspack has the wrong parent | start again at step 1 |
| LArSoft packages one patch ahead of the environment | `fnal_art` not at the release commit | step 3 |
| Right versions, wrong hashes, many packages to build | a `-d` root or a hand pin changed the graph | remove pins; compare with `spack find -l` |
| `dune*` packages at another release's version | no `--require-reuse`, or a `concretizer:reuse:from` setting | new project with `--require-reuse`; remove the setting |
| `Missing dependency not in database`, `find_package(CLHEP)` fails | recipe drift | step 3, then `refresh -f` |
| Same output after a configuration change | stale `local/spack.lock` | `spack mpd refresh -f` |
| `Project <name> is up-to-date` after an edit | MPD compares only its own project config | `spack mpd refresh -f` |
| `ninja: error: loading 'build.ninja'` | build directory exists but configure never ran | `spack mpd build --clean` |
| `An MPD project must be selected` | new shell or other instance | `spack mpd select -p <project>` |
| `BrokenPipeError` from Spack | output piped into `head` | redirect to a file |
