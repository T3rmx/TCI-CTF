# Linux 01 — Enumeration

| Field | Value |
|-------|-------|
| Category | Linux |
| Difficulty | Easy |
| Points | 100 |

## Description

You land in a small Alpine box as a low-privilege user. Someone left
credentials lying around. Time to look carefully.

## Objective

Enumerate the system, find another user's credentials, and read their flag.

## Target

`ssh player@localhost -p 2221` (password `playerctf!`)

## Rules

- Single flag. The checker only accepts `TCI{...}` flags.
- The target is your SSH session to the box.
- Use the Reset Challenge button on the challenge page to start over.

## Hints

1. Start with `/etc/passwd` to list users.
2. Loose config files often hold secrets — check `/etc` and `/opt`.
3. Environment variables of running services are worth a look.
