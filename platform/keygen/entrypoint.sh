#!/bin/sh
# Generates the platform's SSH reset keypair (ed25519).
#
# - Private key stays inside the ctf-keys volume, mounted read-only into the
#   platform (uid 1001). It never leaves the platform.
# - Public key is synced to the ctf-reset-pub volume, mounted read-only into
#   every Linux challenge, which installs it as root's authorized_keys so the
#   platform can trigger in-container resets.
set -e

RESET_PRIV=/keys/ctf_reset_id_ed25519
RESET_PUB=/keys/ctf_reset_id_ed25519.pub

key_invalid() {
  ! ssh-keygen -y -f "$1" 2>/dev/null | cmp -s - "$2"
}

if [ ! -f "$RESET_PRIV" ] || [ ! -f "$RESET_PUB" ] || key_invalid "$RESET_PRIV" "$RESET_PUB"; then
  rm -f "$RESET_PRIV" "$RESET_PUB"
  ssh-keygen -t ed25519 -f "$RESET_PRIV" -N "" -C ctf-reset >/dev/null
  echo "Reset keypair generated."
else
  echo "Reset keypair OK."
fi

chown 1001:1001 "$RESET_PRIV" "$RESET_PUB"
chmod 600 "$RESET_PRIV"
chmod 644 "$RESET_PUB"

mkdir -p /pub
cp -f "$RESET_PUB" /pub/ctf_reset_id_ed25519.pub

echo "Reset keypair ready."
