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

In-browser SSH terminal on the challenge page.

## Rules

- Single flag. The checker only accepts `TCI{...}` flags.
- The target is the terminal session only.

## Hints

1. List scheduled jobs — crontabs can leak scripts.
2. Check directory ownership, not just file permissions.
3. Root runs scripts from `/opt/scripts` every minute.
