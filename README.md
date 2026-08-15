# TCI CTF

Private, Docker-based Capture The Flag training platform for the TCI Team.

## Quick Start

Requirements: Git, Docker, Docker Compose, `sshpass` (for the verification scripts).

```bash
git clone <this-repo>
cd TCI-CTF
./scripts/start.sh
```

`start.sh` creates `.env` with runtime secrets if needed, then builds and starts
the stack. On the very first start a one-shot `ctf-flaggen` container generates
unique random flags and writes only their SHA-256 hashes to a shared volume —
real flags are never stored in `.env` and are never printed anywhere.

Open http://localhost:8080 in a browser.

- Web challenges are attacked directly from the host (curl, Burp, etc.).
- Linux challenges are attacked over SSH from your own terminal:
  `ssh player@localhost -p 2221` (password `playerctf!`). Ports: 2221 / 2222 / 2223.
- Every Linux challenge page has a **Reset Challenge** button. Submitting the
  correct Linux flag also auto-resets that box so it is fresh for the next player.

## Challenges (v1.0 — 6 total)

| ID | Category | Name | Difficulty | Points | Target |
|----|----------|------|------------|--------|--------|
| web01 | Web | SQL Injection | Easy | 100 | http://localhost:8001 |
| web02 | Web | IDOR | Easy–Medium | 100 | http://localhost:8002 |
| web03 | Web | File Upload | Medium | 200 | http://localhost:8003 |
| linux01 | Linux | Enumeration | Easy | 100 | ssh player@localhost -p 2221 |
| linux02 | Linux | Privilege Escalation | Medium | 200 | ssh player@localhost -p 2222 |
| linux03 | Linux | Advanced Linux | Hard | 300 | ssh player@localhost -p 2223 |

**Total: 1000 points**

## Rules

- All flags follow the `TCI{...}` format.
- One flag per challenge. Submit it on the challenge page.
- The flag checker only answers `Correct` or `Wrong`.
- Do not attack the platform, other challenges, or the host infrastructure.
- Everything runs in Docker containers; the host only needs git, Docker, and Docker Compose.

## Layout

```
platform/            CTF platform (Flask + SQLite), keygen + flaggen one-shot services
challenges/web/      Isolated web challenge containers
challenges/linux/    Isolated Linux challenge containers (Alpine, SSH on 2221-2223)
scripts/             env / start / stop / verify / test helpers
docs/                Architecture and team docs
```

## Commands

```bash
./scripts/start.sh                 # create secrets if needed, build, and start
docker compose up -d --build   # start
docker compose down            # stop
docker compose logs -f         # logs
docker compose ps              # status
./scripts/verify.sh            # diagnose keys, hashes, SSH access, reset
./scripts/test.sh              # full verification suite
```

Flags never live in `.env`. To regenerate them from scratch (one time only):
`docker compose down && docker volume rm flag-web01 flag-web02 flag-web03 flag-linux01 flag-linux02 flag-linux03` then start again.
