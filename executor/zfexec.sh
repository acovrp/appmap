#!/system/bin/sh
# appmap executor - one token-gated shell channel as uid 2000.
# start:  nc -L -s 127.0.0.1 -p 8797 sh /path/to/zfexec.sh
# token:  echo -n "$(head -c 24 /dev/urandom | base64 | tr -d '\n=')" > "$APPMAP_TOKEN_FILE"
K=$(cat "${APPMAP_TOKEN_FILE:-/sdcard/Download/.appmap_token}" 2>/dev/null)
read TOK
[ "$TOK" = "$K" ] || { echo "DENIED"; exit 1; }
exec sh
