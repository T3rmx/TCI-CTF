#!/bin/sh
# One-shot flag generator.
#
# - Writes each challenge's real flag into a per-challenge volume
#   (/flags/<cid>/flag.txt, mode 644, root-owned). These volumes are mounted
#   read-only into the challenge containers (web apps read them as their
#   non-root user; Linux boxes copy the value and set their own 600 targets).
#   The real flag never appears in .env, in the platform DB, or on the host
#   as plaintext.
# - Writes only the SHA-256 hash of every flag into /hashes/flags.env, which
#   the platform mounts read-only for its internal checker.
# - Idempotent: keeps existing flags, only fills missing ones.
# - Never prints flag values.
set -e

CHALLENGES="web01 web02 web03 linux01 linux02 linux03"
HASHES=/hashes/flags.env

rand_hex() {
  od -An -N "$1" -tx1 /dev/urandom | tr -d ' \n'
}

count=0
generated=0
: > "$HASHES.tmp"

for cid in $CHALLENGES; do
  dir="/flags/$cid"
  flag_file="$dir/flag.txt"
  mkdir -p "$dir"
  if [ ! -s "$flag_file" ]; then
    printf 'TCI{%s}\n' "$(rand_hex 12)" > "$flag_file"
    generated=$((generated + 1))
  fi
  chmod 644 "$flag_file"
  flag=$(cat "$flag_file" | tr -d '\r\n')
  hash=$(printf '%s' "$flag" | sha256sum | cut -d' ' -f1)
  upper=$(printf '%s' "$cid" | tr '[:lower:]' '[:upper:]')
  printf 'FLAG_%s_HASH=%s\n' "$upper" "$hash" >> "$HASHES.tmp"
  count=$((count + 1))
done

chmod 644 "$HASHES.tmp"
mv "$HASHES.tmp" "$HASHES"

echo "Flags ready: $count total, $generated new (hashes written to /hashes/flags.env)."
