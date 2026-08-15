# Web 02 — IDOR

| Field | Value |
|-------|-------|
| Category | Web |
| Difficulty | Easy-Medium |
| Points | 100 |

## Description

The shared notes service checks that you are logged in, but it does not check
that the notes you view are yours.

## Objective

Read another user's private note that contains the flag.

## Target

```
http://localhost:8002
```

## Rules

- Single flag. The checker only accepts `TCI{...}` flags.
- Use the provided test account.

## Hints

1. Log in with the test account `alice / Password123!`.
2. After login, the URL shows `?user_id=1` — that identifier drives the notes page.
3. Try changing the user identifier in the URL to view someone else's notes.
