#!/bin/sh
set -e

/usr/local/bin/reset.sh

grep -q '^PasswordAuthentication yes' /etc/ssh/sshd_config \
  || echo 'PasswordAuthentication yes' >> /etc/ssh/sshd_config
grep -q '^PermitRootLogin prohibit-password' /etc/ssh/sshd_config \
  || echo 'PermitRootLogin prohibit-password' >> /etc/ssh/sshd_config

ssh-keygen -A >/dev/null 2>&1

/fw.sh

exec /usr/sbin/sshd -D -e
