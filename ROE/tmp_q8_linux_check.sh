#!/usr/bin/env bash
set -euo pipefail

ZIP='/mnt/c/Users/sriva/Downloads/files_to_reorganize (3).zip'
WORKDIR='/tmp/q8_linux_check'

rm -rf "$WORKDIR"
mkdir -p "$WORKDIR"
cd "$WORKDIR"

python3 - <<'PY'
import zipfile
zip_path = r"/mnt/c/Users/sriva/Downloads/files_to_reorganize (3).zip"
with zipfile.ZipFile(zip_path) as zf:
    zf.extractall(".")
PY

printf 'Before all files hash:\n'
find . -type f | LC_ALL=C sort | sha256sum
printf 'Before txt-only hash:\n'
find . -type f -name '*.txt' | LC_ALL=C sort | sha256sum

mapfile -d '' files < <(find . -type f -name '*.txt' -print0)

for file in "${files[@]}"; do
  category="$(grep -m 1 '^category:' "$file" | cut -d' ' -f2- | tr -d '\r')"
  relpath="${file#./}"
  newname="$(printf '%s' "$relpath" | tr '/' '-')"
  mkdir -p "$category"
  mv "$file" "$category/$newname"
done

find . -type d -empty -delete

printf 'After all files hash:\n'
find . -type f | LC_ALL=C sort | sha256sum
printf 'After txt-only hash:\n'
find . -type f -name '*.txt' | LC_ALL=C sort | sha256sum
printf 'Final file list:\n'
find . -type f | LC_ALL=C sort
