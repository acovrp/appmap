#!/bin/sh
# one-shot launcher for the two processes (dev only; use runit/systemd in production)
set -e
TOK=${APPMAP_TOKEN_FILE:-/sdcard/Download/.appmap_token}
[ -f "$TOK" ] || head -c 24 /dev/urandom | base64 | tr -d '\n=' > "$TOK"
nc -L -s 127.0.0.1 -p 8797 sh "$(dirname "$0")/zfexec.sh" &
APPMAP_TOKEN_FILE="$TOK" python3 "$(dirname "$0")/../server/appmap_mcp.py"
