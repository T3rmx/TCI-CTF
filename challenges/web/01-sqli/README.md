# Web 01 — SQL Injection

| Field | Value |
|-------|-------|
| Category | Web |
| Difficulty | Easy |
| Points | 100 |

## Description

The team login portal validates credentials with an old and sloppy SQL query.
Can you get in without knowing anyone's password?

## Objective

Bypass authentication and retrieve the flag from the dashboard.

## Target

```
http://localhost:8001
```

## Rules

- Single flag. The checker only accepts `TCI{...}` flags.
- Everything you need is on the target — no other services are involved.

## Hints

1. Test the login form for unusual characters in the username field.
2. Think about how a single quote might break a `WHERE` clause.
3. `' OR 1=1 --` is the classic escape.
