#!/usr/bin/env sh
# Package the unpacked source as a Minecraft datapack zip.
set -eu
cd "$(dirname "$0")"
mkdir -p dist
rm -f dist/chunklock-remastered-26.3-compat.zip
find . -path ./.git -prune -o -path ./tools -prune -o -path ./dist -prune -o -path ./docs -prune -o \
  -type f ! -name build.sh ! -name LICENSE ! -name NOTICE ! -name README.md -print \
  | sed 's#^\./##' | LC_ALL=C sort > /tmp/chunklock-remastered-files.txt
python3 - <<'PY'
import zipfile
from pathlib import Path
root = Path('.')
names = Path('/tmp/chunklock-remastered-files.txt').read_text().splitlines()
with zipfile.ZipFile('dist/chunklock-remastered-26.3-compat.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for name in names:
        z.write(root / name, name)
PY
echo "wrote dist/chunklock-remastered-26.3-compat.zip"
