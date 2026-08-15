#!/bin/sh
set -e

mkdir -p /run/sshd /home/player/.ssh
cp /keys/ctf_id_ed25519.pub /home/player/.ssh/authorized_keys
chown -R player:player /home/player/.ssh
chmod 700 /home/player/.ssh
chmod 600 /home/player/.ssh/authorized_keys

printf '%s\n' "$FLAG_LINUX01" > /home/alice/flag.txt
chown alice:alice /home/alice/flag.txt
chmod 600 /home/alice/flag.txt

echo 'PasswordAuthentication no' >> /etc/ssh/sshd_config

ssh-keygen -A >/dev/null 2>&1

/fw.sh

exec /usr/sbin/sshd -D -e
