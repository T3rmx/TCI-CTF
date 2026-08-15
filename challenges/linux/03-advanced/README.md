# Linux 03 — Advanced Linux

| Field | Value |
|-------|-------|
| Category | Linux |
| Difficulty | Hard |
| Points | 300 |

## Description

A full attack chain: enumerate, find an overlooked writable area, and abuse a
scheduled task that runs as root.

## Objective

Escalate to root via a misconfigured cron job and read the flag.

## Target

`ssh player@localhost -p 2223` (password `playerctf!`)

## Rules

- Single flag. The checker only accepts `TCI{...}` flags.
- The target is your SSH session to the box.
- Use the Reset Challenge button on the challenge page to start over.

## Hints

1. List scheduled jobs — crontabs can leak scripts.
2. Check directory ownership, not just file permissions.
3. Root runs scripts from `/opt/scripts` every minute.
