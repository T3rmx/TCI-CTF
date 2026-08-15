#!/bin/sh
# Diagnose keygen/flaggen, player SSH access, and the reset endpoint.
#
# Checks, in order:
#   1. Docker daemon reachable
#   2. keygen and flaggen completed successfully
#   3. reset keypair present, matching, owned by the platform user (uid 1001)
#   4. reset public key synced to the ctf-reset-pub volume
#   5. all 6 flag hashes present on the platform (no plaintext flags)
#   6. player SSH (password) works on host ports 2221-2223
#   7. the reset endpoint restores a Linux challenge
#
# Usage: ./scripts/verify.sh
set -e
cd "$(dirname "$0")/.."

pass() { echo "OK:   $1"; }
fail() { echo "FAIL: $1"; exit 1; }

docker info >/dev/null 2>&1 || fail "Docker daemon not reachable"
pass "Docker daemon reachable"

docker compose ps -a --format '{{.Service}} {{.Status}}' | grep -q '^ctf-keygen' || fail "ctf-keygen not present"
for svc in ctf-keygen ctf-flaggen; do
  state=$(docker compose ps -a --format '{{.Status}}' "$svc" 2>/dev/null)
  echo "$state" | grep -q "Exited (0)\|running" || fail "$svc did not complete (status: $state)"
  pass "$svc completed ($state)"
done

keygen_cmd() {
  docker compose run --rm --no-deps --entrypoint sh ctf-keygen -c "$1" 2>/dev/null
}

test -n "$(keygen_cmd 'test -f /keys/ctf_reset_id_ed25519 && echo yes')" || fail "reset private key missing in ctf-keys volume"
pass "reset private key present in ctf-keys volume"
test -n "$(keygen_cmd 'test -f /keys/ctf_reset_id_ed25519.pub && echo yes')" || fail "reset public key missing in ctf-keys volume"
pass "reset public key present in ctf-keys volume"

match=$(keygen_cmd 'ssh-keygen -y -f /keys/ctf_reset_id_ed25519 2>/dev/null | cmp -s - /keys/ctf_reset_id_ed25519.pub && echo match || echo mismatch')
[ "$match" = "match" ] || fail "reset keypair mismatch in ctf-keys volume"
pass "reset private/public keys match"

owned=$(keygen_cmd 'ls -l /keys/ctf_reset_id_ed25519')
echo "$owned" | grep -q ' 1001 ' || fail "reset private key not owned by uid 1001 (platform user)"
pass "reset private key owned by platform user (uid 1001)"

test -n "$(keygen_cmd 'test -f /pub/ctf_reset_id_ed25519.pub && echo yes')" || fail "reset public key missing in ctf-reset-pub volume (linux containers)"
pass "reset public key synced to ctf-reset-pub volume"

hashes=$(docker compose exec -T ctf-platform cat /hashes/flags.env 2>/dev/null) || fail "platform /hashes/flags.env not readable"
for cid in WEB01 WEB02 WEB03 LINUX01 LINUX02 LINUX03; do
  echo "$hashes" | grep -q "^FLAG_${cid}_HASH=" || fail "missing hash for $cid"
done
pass "all 6 flag hashes present on the platform (no plaintext flags)"

command -v sshpass >/dev/null 2>&1 || fail "sshpass not installed on host (needed for player SSH test)"
for port in 2221 2222 2223; do
  out=$(sshpass -p playerctf! ssh -p "$port" -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null \
    -o ConnectTimeout=10 -o LogLevel=ERROR player@localhost 'id' 2>/dev/null || true)
  echo "$out" | grep -q 'uid=' || fail "player SSH on port $port failed: $out"
  pass "player SSH player@localhost:$port works"
done

R=$(curl -fsS --max-time 60 -X POST http://localhost:8080/api/reset/linux01 || true)
echo "$R" | grep -q '"ok":true' || fail "reset linux01 failed: $R"
pass "reset API restores linux01"

echo
echo "ALL VERIFY CHECKS PASSED"
