import logging

import paramiko

log = logging.getLogger("reset")


def reset_challenge(meta, key_path, timeout=30):
    """Trigger an in-container reset via root SSH.

    The Linux images run /usr/local/bin/reset.sh, which restores the
    challenge to its pristine state (flag, perms, cron, player home).
    Returns True on success, False on any failure.
    """
    host = meta.get("host")
    if not host:
        return False
    try:
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(
            host,
            port=22,
            username="root",
            key_filename=key_path,
            look_for_keys=False,
            allow_agent=False,
            timeout=10,
        )
        _, out, err = client.exec_command("/usr/local/bin/reset.sh", timeout=timeout)
        out.channel.recv_exit_status()
        stderr = err.read().decode(errors="replace").strip()
        client.close()
        if stderr:
            log.warning("reset %s: %s", host, stderr)
        return True
    except Exception as exc:
        log.error("reset %s failed: %s", host, exc)
        return False
