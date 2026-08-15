# Linux 02 — Privilege Escalation

| Field | Value |
|-------|-------|
| Category | Linux |
| Difficulty | Medium |
| Points | 200 |

## Description

You have a limited user account on this box. Your sysadmin has granted a
slightly-too-powerful sudo right.

## Objective

Abuse the sudo misconfiguration to read the root-owned flag.

## Target

`ssh player@localhost -p 2222` (password `playerctf!`)

## Rules

- Single flag. The checker only accepts `TCI{...}` flags.
- The target is your SSH session to the box.
- Use the Reset Challenge button on the challenge page to start over.

## Hints

1. Check what you can run with elevated privileges.
2. GTFOBins lists standard escapes for common binaries.
3. `find` can read files when run as root.
