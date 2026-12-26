#!/usr/bin/env bash
# Show which installed applications the theme does not yet cover (what viron-icon-sync would generate).
exec python3 "$(dirname "${BASH_SOURCE[0]}")/viron-icon-sync" --dry-run -v --report "$@"
