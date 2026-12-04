#!/usr/bin/env bash
# Daily sync: crawl https://snutils.com/docs -> staging dir -> validate ->
# mirror generated output into the git repo -> commit only if content changed -> push.
# Exit codes: 0 ok (pushed or no change), 2 crawl failed, 3 validation failed,
# 4 git failure. Failures leave the repo untouched.
set -euo pipefail

REPO=/home/ron/snutils-docs
STAGE=/home/ron/.hermes/cache/snutils-docs-stage
MIN_PAGES=80

[ -f "$REPO/tools/crawl_snutils_docs.py" ] || { echo "ABORT: crawler missing from repo"; exit 3; }

export SNUTILS_DOCS_OUT="$STAGE"
rm -rf "$STAGE"
mkdir -p "$STAGE"

if ! python3 "$REPO/tools/crawl_snutils_docs.py" > "$STAGE/crawl.log" 2>&1; then
  echo "ABORT: crawl exited non-zero"
  tail -20 "$STAGE/crawl.log"
  exit 2
fi

if ! python3 - "$STAGE" "$MIN_PAGES" <<'EOF'
import json, sys
stage, min_pages = sys.argv[1], int(sys.argv[2])
errors = json.load(open(f"{stage}/errors.json"))
manifest = json.load(open(f"{stage}/manifest.json"))
n = manifest["page_count"]
if errors:
    print(f"validation: {len(errors)} errors: {errors[:3]}")
    sys.exit(1)
if n < min_pages:
    print(f"validation: only {n} pages (< {min_pages})")
    sys.exit(1)
print(f"validation ok: {n} pages, 0 errors")
EOF
then
  echo "ABORT: validation failed"
  exit 3
fi

# Mirror generated output only. Repo-owned paths are excluded so --delete never removes them.
rsync -a --delete \
  --exclude='.git' --exclude='crawl.log' --exclude='tools/' \
  --exclude='README.md' --exclude='.gitignore' \
  "$STAGE"/ "$REPO"/

cd "$REPO"
git add -A
if git diff --cached --quiet; then
  echo "no changes since last sync"
  exit 0
fi

changed=$(git diff --cached --name-only | wc -l)
git commit -q -m "docs sync $(date -u +%Y-%m-%dT%H:%MZ): ${changed} files changed" || { echo "ABORT: commit failed"; exit 4; }
git push -q origin HEAD:main || { echo "ABORT: push failed"; exit 4; }
echo "pushed: ${changed} files changed"
git log -1 --oneline
