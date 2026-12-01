#!/usr/bin/env bash
# Run on a clean checkout of the fork default branch with full history.
set -euo pipefail
branch=$(git branch --show-current)
if [[ "$branch" != main ]] || [[ -n "$(git status --porcelain)" ]]; then
  echo "Sync requires a clean main checkout." >&2
  exit 1
fi
upstream=${ATLAS_UPSTREAM:-https://github.com/Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry.git}
git fetch --no-tags "$upstream" refs/heads/main
tip=$(git rev-parse FETCH_HEAD)
if git merge-base --is-ancestor "$tip" HEAD; then
  echo "Main already contains upstream $tip."
  exit 0
fi
base=$(git merge-base HEAD "$tip")
if [[ -z "$base" ]]; then exit 1; fi
# Only changes to the curated data may enter the automatic merge.
while IFS= read -r -d '' path; do
  case "$path" in
    README.md|compareinfo/*.md|words-to-ignore.txt) ;;
    *) echo "Review upstream change to $path before merging $tip." >&2; exit 1 ;;
  esac
done < <(git diff --name-only --no-renames -z "$base" "$tip")
# Prevent special tree entries from replacing catalogue documents.
while IFS= read -r -d '' entry; do
  case "$entry" in
    "100644 blob "*|"100755 blob "*) ;;
    *) echo "Review non-regular source entry before merging." >&2; exit 1 ;;
  esac
done < <(git ls-tree -r -z "$tip" -- README.md compareinfo words-to-ignore.txt)
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
trap 'git merge --abort >/dev/null 2>&1 || true' EXIT
git merge --no-ff --no-commit "$tip"
python -m unittest discover -s tests -q
python -m atlas check
python -m atlas build --out build
git commit -m "Sync curated entries from upstream ${tip:0:12}"
git push origin HEAD:refs/heads/main
trap - EXIT
