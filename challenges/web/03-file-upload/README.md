# Web 03 — File Upload

| Field | Value |
|-------|-------|
| Category | Web |
| Difficulty | Medium |
| Points | 200 |

## Description

A report preview service lets you upload documents and renders them as HTML.
The upload filter looks easy to trick.

## Objective

Exploit the upload/render feature to read the server-side flag file.

## Target

```
http://localhost:8003
```

## Rules

- Single flag. The checker only accepts `TCI{...}` flags.
- The flag file is `/app/flag.txt` on the challenge server.

## Hints

1. The upload only checks the file extension.
2. Reports are rendered as templates server-side.
3. Jinja2 template payloads can access Python internals.
