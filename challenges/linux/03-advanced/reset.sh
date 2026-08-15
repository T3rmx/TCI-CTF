#!/bin/sh
# Restore the challenge to its pristine state. Safe to run repeatedly.
# Run as root by the platform (via SSH) for the reset button, and once at
# container start by the entrypoint.
set -e

mkdir -p /run/sshd /root/.ssh /home/player/.ssh

cp /keys/ctf_reset_id_ed25519.pub /root/.ssh/authorized_keys
chmod 700 /root/.ssh
chmod 600 /root/.ssh/authorized_keys

echo 'player:playerctf!' | chpasswd

cp /base/backup.sh /opt/scripts/backup.sh
chown root:ops /opt/scripts/backup.sh
chmod 775 /opt/scripts/backup.sh

cp /base/crontab.root /etc/crontabs/root
chmod 644 /etc/crontabs/root

cp /flag/flag.txt /root/flag.txt
chown root:root /root/flag.txt
chmod 600 /root/flag.txt

find /home/player -mindepth 1 -delete 2>/dev/null || true
mkdir -p /home/player/.ssh
chown -R player:player /home/player
chmod 700 /home/player/.ssh

killall crond 2>/dev/null || true
/usr/sbin/crond -b
