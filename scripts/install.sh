#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
REPO_DIR=$(cd "$SCRIPT_DIR/.." && pwd)
DEST_ROOT="${CODEX_HOME:-$HOME/.codex}/pets"
FORCE=0
PET_IDS=()

usage() {
  cat <<'EOF'
Usage: ./scripts/install.sh [--force] [pet-id ...]

Install all pets when no pet IDs are supplied.
Available IDs: jinyan-maine-coon, lumi
EOF
}

for arg in "$@"; do
  case "$arg" in
    --force)
      FORCE=1
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    -*)
      echo "Unknown option: $arg" >&2
      usage >&2
      exit 2
      ;;
    *)
      PET_IDS+=("$arg")
      ;;
  esac
done

if [[ ${#PET_IDS[@]} -eq 0 ]]; then
  PET_IDS=(jinyan-maine-coon lumi)
fi

mkdir -p "$DEST_ROOT"

for pet_id in "${PET_IDS[@]}"; do
  source_dir="$REPO_DIR/pets/$pet_id"
  destination="$DEST_ROOT/$pet_id"

  if [[ ! -f "$source_dir/pet.json" || ! -f "$source_dir/spritesheet.webp" ]]; then
    echo "Unknown or incomplete pet package: $pet_id" >&2
    exit 1
  fi

  if [[ -e "$destination" && $FORCE -ne 1 ]]; then
    echo "Already installed: $destination (use --force to replace)" >&2
    exit 1
  fi

  staging_dir=$(mktemp -d "${DEST_ROOT}/.${pet_id}.install.XXXXXX")
  cp "$source_dir/pet.json" "$source_dir/spritesheet.webp" "$staging_dir/"

  if [[ -e "$destination" ]]; then
    backup_dir="${destination}.backup.$(date +%Y%m%d%H%M%S)"
    mv "$destination" "$backup_dir"
    echo "Backed up existing package to $backup_dir"
  fi

  mv "$staging_dir" "$destination"
  echo "Installed $pet_id to $destination"
done

echo "Restart Codex Desktop to load the installed pets."
