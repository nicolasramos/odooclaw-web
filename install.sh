#!/usr/bin/env bash
# OdooClaw one-shot installer.
# macOS: Apple Silicon goes to the platform-detecting script on main (MLX via
# oMLX; never llama.cpp). Linux: pinned to the latest release (llama.cpp).
set -eo pipefail
if [ "$(uname -s)" = "Darwin" ]; then
  curl -fsSL https://raw.githubusercontent.com/nicolasramos/odooclaw/main/odooclaw/scripts/setup-local.sh | bash
else
  curl -fsSL https://raw.githubusercontent.com/nicolasramos/odooclaw/v1.2.4/odooclaw/scripts/setup-local.sh | bash
fi
