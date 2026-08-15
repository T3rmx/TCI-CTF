#!/bin/sh
# Restore the challenge to its pristine state. Safe to run repeatedly.
# Run as root by the platform (via SSH) for the reset button, and once at
# container start by the entrypoint.
set -e

mkdir -p /run/sshd /root/.ssh /home/alice /home/player/.ssh

cp /keys/ctf_reset_id_ed25519.pub /root/.ssh/authorized_keys
chmod 700 /root/.ssh
chmod 600 /root/.ssh/authorized_keys

echo 'player:playerctf!' | chpasswd
echo 'alice:Winter2024!' | chpasswd

cp /base/team.cfg /etc/team.cfg
chmod 644 /etc/team.cfg

find /home/alice -mindepth 1 -delete 2>/dev/null || true
cp /flag/flag.txt /home/alice/flag.txt
chown alice:alice /home/alice/flag.txt
chmod 600 /home/alice/flag.txt

find /home/player -mindepth 1 -delete 2>/dev/null || true
mkdir -p /home/player/.ssh
chown -R player:player /home/player
chmod 700 /home/player/.ssh
