# Codex v2 pet package format

Each installable package is a directory containing exactly the runtime files Codex Desktop needs:

```text
<pet-id>/
├── pet.json
└── spritesheet.webp
```

## Manifest

`pet.json` uses this structure:

```json
{
  "id": "example-cat",
  "displayName": "Example Cat",
  "description": "A short description.",
  "spriteVersionNumber": 2,
  "spritesheetPath": "spritesheet.webp"
}
```

The package directory and `id` must match. `spritesheetPath` must point to the packaged atlas.

## Atlas

The v2 atlas is a `1536x2288` PNG or WebP image arranged as eight columns by eleven rows. Every cell is `192x208` pixels.

Rows 0–8 contain the standard animation states:

1. idle
2. running right
3. running left
4. waving
5. jumping
6. failed
7. waiting for user input
8. active task work
9. review

Rows 9–10 contain sixteen look directions in clockwise order, beginning at up/12 o'clock. Transparent pixels surround each sprite.

This repository distributes only complete, validated v2 packages. Generation sources and intermediate row assets are intentionally excluded from installable packages.
