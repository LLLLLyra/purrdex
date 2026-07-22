# Installation

## Requirements

- Codex Desktop with custom v2 pet support
- macOS or another Unix-like environment for the included shell installer
- A shell with standard `cp`, `mkdir`, and `mktemp` commands

## Install with the CLI

From the repository root:

```bash
./purrdex install --all
```

Install selected packages by ID:

```bash
./purrdex install maine-coon
./purrdex install ragdoll
```

The default destination is:

```text
~/.codex/pets/<pet-id>/
```

If `CODEX_HOME` is set, the installer uses `$CODEX_HOME/pets` instead.

## Manual installation

Copy both files from a package directory into a directory whose name matches the manifest ID:

```bash
mkdir -p ~/.codex/pets/ragdoll
cp pets/ragdoll/pet.json pets/ragdoll/spritesheet.webp ~/.codex/pets/ragdoll/
```

Restart Codex Desktop after copying the files. The pet should then appear in the app's pet selector.

## Existing installations

The installer refuses to overwrite an existing package by default. Use `--force` only after reviewing the package you are replacing:

```bash
./purrdex install --force ragdoll
```

## Troubleshooting

- Confirm the package directory name matches the `id` in `pet.json`.
- Confirm both `pet.json` and `spritesheet.webp` are present.
- Run `./purrdex verify` from the repository root.
- Confirm `spriteVersionNumber` is `2` and the atlas is `1536x2288`.
- Fully quit and restart Codex Desktop after installation.
