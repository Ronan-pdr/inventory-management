#!/usr/bin/env bash
# Copies this repository's own client app into the run directory.
set -eu
ROOT="$(cd "$(dirname "$0")/../../../../.." && pwd)"
mkdir -p client
(cd "$ROOT/client" && tar --exclude node_modules --exclude dist -cf - .) | (cd client && tar -xf -)
