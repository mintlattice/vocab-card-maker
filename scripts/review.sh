#!/usr/bin/env bash
set -euo pipefail

echo "Changed files since ${1:-HEAD~1}:" >&2
git diff --name-only "${1:-HEAD~1}"
