#!/usr/bin/env python3
"""Verify installable Codex v2 pet packages without third-party dependencies."""

from __future__ import annotations

import hashlib
import json
import struct
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
EXPECTED_SIZE = (1536, 2288)


def webp_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if len(data) < 30 or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise ValueError("not a RIFF WebP file")

    chunk = data[12:16]
    payload = data[20:]
    if chunk == b"VP8X":
        width = 1 + int.from_bytes(payload[4:7], "little")
        height = 1 + int.from_bytes(payload[7:10], "little")
        return width, height
    if chunk == b"VP8L":
        if payload[0] != 0x2F:
            raise ValueError("invalid VP8L signature")
        bits = int.from_bytes(payload[1:5], "little")
        return 1 + (bits & 0x3FFF), 1 + ((bits >> 14) & 0x3FFF)
    if chunk == b"VP8 ":
        if payload[3:6] != b"\x9d\x01\x2a":
            raise ValueError("invalid VP8 frame header")
        width, height = struct.unpack_from("<HH", payload, 6)
        return width & 0x3FFF, height & 0x3FFF
    raise ValueError(f"unsupported WebP chunk {chunk!r}")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def verify_pet(entry: dict[str, object]) -> list[str]:
    errors: list[str] = []
    pet_id = str(entry.get("id", ""))
    package_dir = ROOT / str(entry.get("packagePath", ""))
    manifest_path = package_dir / "pet.json"
    atlas_path = package_dir / "spritesheet.webp"
    preview_path = ROOT / str(entry.get("previewPath", ""))

    for path in (manifest_path, atlas_path, preview_path):
        if not path.is_file():
            errors.append(f"{pet_id}: missing {path.relative_to(ROOT)}")
    if errors:
        return errors

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{pet_id}: invalid pet.json: {exc}"]

    expected_manifest = {
        "id": pet_id,
        "spriteVersionNumber": 2,
        "spritesheetPath": "spritesheet.webp",
    }
    for key, expected in expected_manifest.items():
        if manifest.get(key) != expected:
            errors.append(
                f"{pet_id}: pet.json {key!r} is {manifest.get(key)!r}, expected {expected!r}"
            )
    if package_dir.name != pet_id:
        errors.append(f"{pet_id}: package directory must match the manifest ID")

    try:
        actual_size = webp_size(atlas_path)
        if actual_size != EXPECTED_SIZE:
            errors.append(
                f"{pet_id}: atlas is {actual_size[0]}x{actual_size[1]}, "
                f"expected {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}"
            )
    except (OSError, ValueError, struct.error) as exc:
        errors.append(f"{pet_id}: cannot inspect spritesheet.webp: {exc}")

    expected_hash = str(entry.get("spritesheetSha256", ""))
    actual_hash = sha256(atlas_path)
    if actual_hash != expected_hash:
        errors.append(
            f"{pet_id}: SHA-256 mismatch ({actual_hash}, expected {expected_hash})"
        )
    return errors


def main() -> int:
    collection_path = ROOT / "collection.json"
    try:
        collection = json.loads(collection_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"collection.json is invalid: {exc}", file=sys.stderr)
        return 1

    errors: list[str] = []
    pets = collection.get("pets")
    if not isinstance(pets, list) or not pets:
        errors.append("collection.json must contain a non-empty pets array")
    else:
        seen: set[str] = set()
        for entry in pets:
            if not isinstance(entry, dict):
                errors.append("collection.json contains a non-object pet entry")
                continue
            pet_id = str(entry.get("id", ""))
            if not pet_id or pet_id in seen:
                errors.append(f"invalid or duplicate pet ID: {pet_id!r}")
                continue
            seen.add(pet_id)
            errors.extend(verify_pet(entry))

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"Verified {len(pets)} Codex v2 pet packages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
