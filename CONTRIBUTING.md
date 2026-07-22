# Contributing

Thank you for helping improve Codex Cat Pets.

## Before opening a pull request

1. Use a unique, lowercase, hyphenated package ID.
2. Add the complete pet package under `pets/<pet-id>/`.
3. Include a contact-sheet preview under `previews/`.
4. Add the pet to `collection.json` and update the README table.
5. Run `python3 scripts/verify.py` and include the result in the pull request.

## Pet quality requirements

- `pet.json` must use `spriteVersionNumber: 2`.
- `spritesheet.webp` must be exactly `1536x2288` pixels.
- The package must contain the nine standard animation rows and sixteen clockwise look directions required by the Codex v2 pet format.
- All used cells must have a transparent background and a consistent character identity.
- Contributors must have the right to publish every submitted image and must not include third-party logos, trademarks, or copyrighted characters without permission.

See [docs/PET_FORMAT.md](docs/PET_FORMAT.md) for the package contract.

## Commit and pull request style

Use a short imperative subject, for example:

```text
Add silver tabby Maine Coon pet
```

Keep each pull request focused on one pet or one coherent maintenance change. Explain the visual source, validation performed, and any compatibility notes.

## License

By submitting a contribution, you agree that it is licensed under the Apache License 2.0.
