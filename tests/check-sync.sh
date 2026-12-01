#!/usr/bin/env bash
# Exercise actual fetch, merge, validation and push against disposable local Git repositories.
set -euo pipefail
base=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git init -q -b main "$tmp/source"
git -C "$tmp/source" config user.name "Sync test"
git -C "$tmp/source" config user.email "test@example.invalid"
cp "$base/README.md" "$tmp/source/README.md"
git -C "$tmp/source" add README.md
git -C "$tmp/source" commit -qm "Catalogue"
git clone -q --bare "$tmp/source" "$tmp/fork.git"
git clone -q "$tmp/fork.git" "$tmp/work"
cd "$tmp/work"
git config user.name "Sync test"
git config user.email "test@example.invalid"
cp -r "$base/atlas" "$base/automation" "$base/tests" .
cp "$base/.gitignore" .
git add .
git commit -qm 'Add Atlas tools'
git push -q origin main
export ATLAS_UPSTREAM="$tmp/source"
head=$(git rev-parse HEAD)
bash automation/sync-upstream.sh
test "$head" = "$(git rev-parse HEAD)"
printf '\n- [Test calculator](https://example.org/test)\nOffline fixture for validation.\n' >> "$tmp/source/README.md"
git -C "$tmp/source" commit -qam 'New model'
bash automation/sync-upstream.sh
git merge-base --is-ancestor "$(git -C "$tmp/source" rev-parse HEAD)" HEAD
test "$(git rev-parse HEAD)" = "$(git --git-dir="$tmp/fork.git" rev-parse main)"
head=$(git rev-parse HEAD)
printf '\n- [Broken](invalid)\n' >> "$tmp/source/README.md"
git -C "$tmp/source" commit -qam 'Malformed listing'
if bash automation/sync-upstream.sh; then exit 1; fi
test -z "$(git status --porcelain)"
test "$head" = "$(git rev-parse HEAD)"
touch "$tmp/source/example.py"
git -C "$tmp/source" add example.py
git -C "$tmp/source" commit -qm 'Requires review'
if bash automation/sync-upstream.sh; then exit 1; fi
test "$head" = "$(git --git-dir="$tmp/fork.git" rev-parse main)"
echo 'Sync verified: unchanged, eligible merge, invalid catalogue rollback, code-change hold.'
