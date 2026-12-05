#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

python3 06-harness/edit-exact --test

: "${FORBIDDEN_TERMS:?set FORBIDDEN_TERMS (regex of client identifiers; kept out of the repo on purpose)}"
pattern="${FORBIDDEN_TERMS}|[A-Za-z0-9._%+-]+@(gmail|hotmail|outlook)\.com|/Users/|/home/[a-z]"
if grep -rInE -i "$pattern" --exclude-dir=.git --exclude=check.sh . ; then
  echo "data gate: forbidden term found" >&2
  exit 1
fi
if grep -rInE "\b[A-Z][A-Z0-9]{1,9}-[0-9]{2,}\b" --exclude-dir=.git --exclude='*.svg' . | grep -vE "SHA-256|ISO-8601|UTF-8|E[1-5]-|AI-|FIFO-" ; then
  echo "data gate: something that looks like a ticket key" >&2
  exit 1
fi
echo "check: ok"
