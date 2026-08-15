# TCI CTF — Agent Instructions

## Read this first

`AGENT.md` is the authoritative project specification (v1.0). Read it fully before changing anything.
Architectural decisions there cannot be overridden without explicit approval from the project owner.

## Project snapshot

Private Docker-based CTF training platform for the TCI team. No public accounts, no cloud.
Single UI at `http://localhost:8080` (service `ctf-platform`) hosting the dashboard, challenge list,
internal Flag Checker, scoring, and SQLite. 6 isolated challenge containers: 3 web + 3 Linux
(`challenges/{web,linux}/NN-name/`). Linux challenges are Alpine-based, reachable only through the
in-browser SSH terminal (never via host ports or host SSH).

## Commands

- Start: `docker compose up -d --build`
- Stop: `docker compose down`
- Logs: `docker compose logs -f`
- Status: `docker compose ps`
- Minimum verification after changes: `docker compose build && docker compose up -d && docker compose ps && docker compose logs` then check `http://localhost:8080`.

## Hard constraints

- All flags are `TCI{...}`. Never hardcode real flags in source or commit them to git.
  Flags are injected at runtime via compose env vars (e.g. `FLAG_WEB01`) into BOTH the platform
  checker and the challenge container. Linux containers write their flag to a root-owned file via
  the entrypoint. Never store flags as `flag.txt` in challenge source.
- Flag Checker is an internal module of `ctf-platform` — never a separate container. It returns only
  `Correct`/`Wrong`; never the expected flag, partial flag, or brute-force feedback. The frontend and
  API must never receive the flag list.
- No `privileged: true`, no Docker socket mount, no `network_mode: host`, no host filesystem mounts,
  non-root where practical. Dedicated internal network `ctf-network`.
- `localhost:8080` is fixed. Web challenges expose fixed host ports (8001-8003). Linux challenges
  expose NO host ports — SSH only via the platform's WebSocket terminal (paramiko, key-based auto-login).
  The platform's private key never leaves the platform.
- No public auth, Kubernetes, Redis, PostgreSQL, MySQL, Firebase, or cloud services. SQLite only.
- Challenges stay isolated: each container holds only its own flag, never the flag DB or platform
  secrets. One primary objective / one vulnerability / one intended path / one flag per challenge;
  do not add accidental extra vulnerabilities.
- Linux containers run a container-local egress firewall (`fw.sh`, iptables + `NET_ADMIN`): the
  player shell cannot open new connections to the platform or other challenges; only the platform's
  inbound SSH (tcp/22) is allowed. Keep this intact when touching Linux images.
- Project name (TCI CTF), version (1.0), port, architecture, and challenge count are fixed.

## Verification obligations

Never claim success without actually running it. For every challenge: intended attack path works,
correct flag accepted, wrong flag rejected. Linux challenges must also pass a terminal connect +
command test. The environment must survive `docker compose down` + `up -d` with no manual repair.
Full security checklist is AGENT.md §44; per-challenge DoD is §45.

## Layout and conventions

- `platform/` — ctf-platform app (Flask + SQLite + paramiko). Entrypoint `platform/app/app.py`.
- `challenges/web/NN-*` and `challenges/linux/NN-*` — isolated challenge containers. Each has its own
  `Dockerfile` and player `README.md` (name, category, difficulty, points, description, objective,
  target, rules, hints — never solutions or flags).
- `scripts/` — build.sh, start.sh, stop.sh, test.sh. `docs/` — architecture/rules/authors/contributing.
- Everything runs in containers; the host needs only git + Docker + Docker Compose. Kali-compatible
  but never Kali-specific paths or packages.
- Implement in spec order (AGENT.md §48): platform → flag system → docker infra → web → linux →
  terminal → testing → docs. Do not build future-version features (§49) unless asked.
