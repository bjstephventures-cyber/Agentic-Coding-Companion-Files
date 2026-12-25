#!/usr/bin/env bash
set -eu

LAB_DIR=$(mktemp -d)
cleanup() {
  rm -rf "$LAB_DIR"
}
trap cleanup EXIT

cd "$LAB_DIR"
git init -q
git config user.name "Book Control Lab"
git config user.email "book-control-lab@example.test"

cat > README.md <<'TEXT'
# Control Lab

Baseline sentence.
TEXT

git add README.md
git commit -q -m "Create baseline"

if [ -n "$(git status --short)" ]; then
  echo "FAIL: baseline working tree is not clean"
  exit 1
fi

printf '\nIntentional change.\n' >> README.md

if ! git diff -- README.md | grep -q "Intentional change"; then
  echo "FAIL: expected diff was not found"
  exit 1
fi

git restore README.md

if [ -n "$(git status --short)" ]; then
  echo "FAIL: working tree is not clean after restore"
  exit 1
fi

if ! git log --oneline -1 | grep -q "Create baseline"; then
  echo "FAIL: baseline commit was not found"
  exit 1
fi

echo "PASS: baseline, diff, restore, and clean-status checks completed"
