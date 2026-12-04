#!/usr/bin/env bash
# OdooClaw one-shot installer. Pinned to the latest release by the site build.
set -e
exec curl -fsSL https://raw.githubusercontent.com/nicolasramos/odooclaw/v1.2.4/odooclaw/scripts/setup-local.sh | bash
