#!/bin/sh
set -e

if [ ! -f /keys/ctf_id_ed25519 ]; then
  ssh-keygen -t ed25519 -f /keys/ctf_id_ed25519 -N "" -C ctf-platform >/dev/null
fi

chown 1001:1001 /keys/ctf_id_ed25519 /keys/ctf_id_ed25519.pub

mkdir -p /pub
cp -f /keys/ctf_id_ed25519.pub /pub/ctf_id_ed25519.pub

echo "SSH keypair ready."
