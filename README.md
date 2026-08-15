# TCI CTF

Private, Docker-based Capture The Flag training platform for the TCI Team.

## Quick Start

Requirements: Git, Docker, Docker Compose (Kali-compatible, works on any modern Linux).

```bash
git clone <this-repo>
cd TCI-CTF
docker compose up -d --build
```

Open http://localhost:8080 in a browser.

- Web challenges are attacked directly from the host (curl, Burp, etc.).
- Linux challenges are accessed through the in-browser SSH terminal on each challenge page.

## Challenges (v1.0 — 6 total)

| ID | Category | Name | Difficulty | Points |
|----|----------|------|------------|--------|
| web01 | Web | SQL Injection | Easy | 100 |
| web02 | Web | IDOR | Easy–Medium | 100 |
| web03 | Web | File Upload | Medium | 200 |
| linux01 | Linux | Enumeration | Easy | 100 |
| linux02 | Linux | Privilege Escalation | Medium | 200 |
| linux03 | Linux | Advanced Linux | Hard | 300 |

**Total: 1000 points**

## Rules

- All flags follow the `TCI{...}` format.
- One flag per challenge. Submit it on the challenge page.
- The flag checker only answers `Correct` or `Wrong`.
- Do not attack the platform, other challenges, or the host infrastructure.
- Everything runs in Docker containers; the host only needs git, Docker, and Docker Compose.

## Layout

```
platform/            CTF platform (Flask + SQLite + SSH terminal)
challenges/web/      Isolated web challenge containers
challenges/linux/    Isolated Linux challenge containers (Alpine, SSH terminal only)
scripts/             build / start / stop / test helpers
docs/                Architecture and team docs
```

## Commands

```bash
docker compose up -d --build   # start
docker compose down            # stop
docker compose logs -f         # logs
docker compose ps              # status
```

See `AGENT.md` for the full project specification.
