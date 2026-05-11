#!/usr/bin/env bash
set -euo pipefail

target_dir="${1:-.}"

cd "$target_dir"

mapfile -d '' files < <(find . -type f -name '*.txt' -print0)

for file in "${files[@]}"; do
  category="$(grep -m 1 '^category:' "$file" | cut -d' ' -f2- | tr -d '\r')"
  relpath="${file#./}"
  newname="$(printf '%s' "$relpath" | tr '/' '-')"

  mkdir -p "$category"
  mv "$file" "$category/$newname"
done

find . -type d -empty -delete
find . -type f | LC_ALL=C sort | sha256sum
