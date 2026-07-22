# Codex Cat Pets

Community-made animated cat pets for the Codex desktop app.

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

## Install

Clone the repository and run:

```bash
./scripts/install.sh
```

To install one pet only:

```bash
./scripts/install.sh jinyan-maine-coon
./scripts/install.sh lumi
```

The installer copies each package to `${CODEX_HOME:-$HOME/.codex}/pets/<pet-id>`. Restart Codex Desktop after installation, then select the pet in the app's appearance or pet settings.

If a package with the same ID is already installed, the script stops instead of overwriting it. Pass `--force` to replace an existing package:

```bash
./scripts/install.sh --force lumi
```

See [Installation](docs/INSTALLATION.md) for manual steps and troubleshooting.

## Verify

Run the repository's dependency-free verifier before installing or contributing:

```bash
python3 scripts/verify.py
```

It checks package metadata, file hashes, sprite version, and the required v2 atlas dimensions.

## Repository layout

```text
codex-cat-pets/
├── pets/
│   ├── jinyan-maine-coon/
│   └── lumi/
├── previews/
├── docs/
└── scripts/
```

The package format is documented in [Pet package format](docs/PET_FORMAT.md).

## Contributing

Bug reports, documentation improvements, and new cat pets are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

Licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attribution and project notices.
