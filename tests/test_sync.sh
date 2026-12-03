#!/usr/bin/env bash
set -euo pipefail
base=$(pwd); tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
git init -q -b main "$tmp/up"; git -C "$tmp/up" config user.name S; git -C "$tmp/up" config user.email s@e.invalid
cp "$base/data/catalog_sources.md" "$tmp/up/README.md"
git -C "$tmp/up" add README.md && git -C "$tmp/up" commit -qm Seed
git clone -q --bare "$tmp/up" "$tmp/fork.git"; git clone -q "$tmp/fork.git" "$tmp/w"
git -C "$tmp/w" config user.name S; git -C "$tmp/w" config user.email s@e.invalid
mkdir -p "$tmp/w/data" "$tmp/w/scripts" "$tmp/w/src" "$tmp/w/tests" "$tmp/w/notebooks"
cp "$base/data/catalog_sources.md" "$tmp/w/data/"
cp -r "$base/src/atomistic_studio" "$base/src/atlas" "$tmp/w/src/"
cp "$base/scripts/sync_upstream.sh" "$tmp/w/scripts/"; cp "$base/tests/test_core.py" "$tmp/w/tests/"
cp "$base/notebooks/Atomistic_Studio_Quickstart.ipynb" "$tmp/w/notebooks/"; cp "$base/README.md" "$base/pyproject.toml" "$tmp/w/"
git -C "$tmp/w" add . && git -C "$tmp/w" commit -qm Init && git -C "$tmp/w" push -q origin HEAD:refs/heads/main
cd "$tmp/w"; export QAS_UPSTREAM="$tmp/up"
rh=$(sha256sum README.md); hd=$(git rev-parse HEAD)
bash scripts/sync_upstream.sh; test "$hd" = "$(git rev-parse HEAD)"
printf '\n- [TestMLIP](https://example.org/test-mlip) Universal potential.\n' >> "$tmp/up/README.md"
git -C "$tmp/up" commit -qam Add && bash scripts/sync_upstream.sh && grep -q TestMLIP data/catalog_sources.md
test "$rh" = "$(sha256sum README.md)"
hd=$(git rev-parse HEAD)
printf '\n- [Bad](invalid-url)\n' >> "$tmp/up/README.md"
git -C "$tmp/up" commit -qam Bad
if bash scripts/sync_upstream.sh; then exit 1; fi
test "$hd" = "$(git rev-parse HEAD)"
echo "Sync test PASSED."
