# Purrdex

Cute cats. Cool moves. One tiny CLI for Codex Desktop.

This repository currently includes two Codex v2 pets: Jinyan, a golden Maine Coon, and Lumi, a blue-eyed seal-bicolor Ragdoll. Each package contains a validated `1536x2288` WebP sprite atlas and a Codex-compatible `pet.json` manifest.

> [!NOTE]
> This is an independent community project and is not affiliated with or endorsed by OpenAI.

## Available pets

| Pet | Breed | Package ID | Preview |
| --- | --- | --- | --- |
| Jinyan (金焰) | Golden Maine Coon | `jinyan-maine-coon` | [View contact sheet](previews/jinyan-maine-coon.png) |
| Lumi | Seal-bicolor Ragdoll | `lumi` | [View contact sheet](previews/lumi.png) |

### Jinyan — Maine Coon

![Jinyan animation contact sheet](previews/jinyan-maine-coon.png)

### Lumi — Ragdoll

![Lumi animation contact sheet](previews/lumi.png)

## CLI

Purrdex ships with a dependency-light command-line interface:

```bash
./purrdex list
./purrdex verify
```

## Install

Clone the repository and run:

```bash
./purrdex install --all
```

To install one pet only:

```bash
./purrdex install jinyan-maine-coon
./purrdex install lumi
```

The installer copies each package to `${CODEX_HOME:-$HOME/.codex}/pets/<pet-id>`. Restart Codex Desktop after installation, then select the pet in the app's appearance or pet settings.

If a package with the same ID is already installed, the script stops instead of overwriting it. Pass `--force` to replace an existing package:

```bash
./purrdex install --force lumi
```

See [Installation](docs/INSTALLATION.md) for manual steps and troubleshooting.

## Verify

Run the repository's dependency-free verifier before installing or contributing:

```bash
./purrdex verify
```

It checks package metadata, file hashes, sprite version, and the required v2 atlas dimensions.

## Repository layout

```text
purrdex/
├── purrdex
├── pets/
│   ├── jinyan-maine-coon/
│   └── lumi/
├── previews/
├── docs/
└── scripts/
```

The package format is documented in [Pet package format](docs/PET_FORMAT.md). The lower-level scripts remain available for maintainers, but end users can do everything through `./purrdex`.

## Wishlist

Purrdex is intentionally small today, but the cat tree has plenty of room to grow. Suggestions and pull requests are welcome—[open an issue](https://github.com/LLLLLyra/purrdex/issues/new) to propose a cat or vote for an improvement.

### More cats

- [ ] Silver-tabby Maine Coon
- [ ] Traditional seal-point Ragdoll
- [ ] Orange tabby
- [ ] Tuxedo cat
- [ ] British Shorthair
- [ ] Siamese
- [ ] Black cat
- [ ] Calico
- [ ] Community-designed original cats and seasonal variants

Every new pet should preserve a distinctive silhouette and personality across all nine standard animations and sixteen look directions.

### Bug fixes and polish

- [ ] Make multi-pet installation transactional, with automatic rollback when one package fails.
- [ ] Generate `purrdex list` directly from `collection.json` instead of maintaining a second hard-coded catalog.
- [ ] Add safe `update`, `uninstall`, and `restore` commands with explicit backups.
- [ ] Support installing a versioned pet directly from a GitHub Release without cloning the full repository.
- [ ] Add native PowerShell installation support and document Windows and Linux paths.
- [ ] Expand CI beyond dimensions and hashes to catch transparency, empty-cell, animation-order, and look-direction regressions.
- [ ] Add per-pet version metadata and compatibility checks for future Codex sprite formats.
- [ ] Improve error messages when Codex Desktop, `CODEX_HOME`, or a package directory cannot be detected.

## Contributing

Bug reports, documentation improvements, and new cat pets are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

Licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attribution and project notices.
