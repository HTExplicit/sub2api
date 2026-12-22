#!/usr/bin/env bash
set -euo pipefail
unit="$(dirname "$0")/../sub2api.service"
grep -Fxq 'ExecStart=/opt/sub2api/sub2api' "$unit"
test "$(grep '^ExecReload=' "$unit")" = 'ExecReload=/bin/kill -USR2 $MAINPID'
