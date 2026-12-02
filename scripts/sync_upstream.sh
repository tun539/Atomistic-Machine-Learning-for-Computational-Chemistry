#!/usr/bin/env bash
# Safely sync upstream Eipgen catalogue into data/ preserving flagship README & DAG lineage.
set -euo pipefail
[[ "$(git branch --show-current)" == main && -z "$(git status --porcelain)" ]] || { echo "Requires clean main." >&2; exit 1; }
up="${QAS_UPSTREAM:-https://github.com/Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry.git}"
git fetch --no-tags --quiet "$up" refs/heads/main
tip=$(git rev-parse FETCH_HEAD)
if git merge-base --is-ancestor "$tip" HEAD; then
  echo "Up to date at ${tip:0:12}."
  exit 0
fi
base=$(git merge-base HEAD "$tip" || true)
if [[ -n "$base" ]]; then
  while IFS= read -r -d '' p; do
    case "$p" in
      README.md|compareinfo/*.md|words-to-ignore.txt) ;;
      *) echo "Review upstream change to $p before merging ${tip:0:12}." >&2; exit 1 ;;
    esac
  done < <(git diff --name-only --no-renames -z "$base" "$tip")
  while IFS= read -r -d '' e; do
    case "$e" in "100644 blob "*|"100755 blob "*) ;; *) echo "Non-blob upstream entry." >&2; exit 1 ;; esac
  done < <(git ls-tree -r -z "$tip" -- README.md compareinfo words-to-ignore.txt)
fi
trap 'git merge --abort >/dev/null 2>&1 || true; git checkout -- data/ >/dev/null 2>&1 || true' EXIT
[[ -n "$base" ]] && git merge -s ours --no-ff --no-commit "$tip"
mkdir -p data
git show "$tip:README.md" > data/catalog_sources.md
git cat-file -e "$tip:compareinfo/compare.md" 2>/dev/null && git show "$tip:compareinfo/compare.md" > data/compare.md || true
git cat-file -e "$tip:words-to-ignore.txt" 2>/dev/null && git show "$tip:words-to-ignore.txt" > data/words-to-ignore.txt || true
if ! (PYTHONPATH=src python -m atomistic_studio check && PYTHONPATH=src python -m pytest -q); then
  echo "Rolled back invalid upstream ${tip:0:12}." >&2; exit 1
fi
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add data/ && git commit -m "chore(sync): upstream ${tip:0:12}" && git push origin HEAD:refs/heads/main
trap - EXIT
