#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
export HASHNODE_BRIDGE_SECRET="${HASHNODE_BRIDGE_SECRET:-}"
exec python3 scripts/hashnode_playwright_bridge.py --serve --port "${HASHNODE_BRIDGE_PORT:-5688}"
