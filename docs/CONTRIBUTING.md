# TCI CTF — Contributing

## Setup

1. Copy `.env.example` to `.env` and set real flag values and session secrets.
2. Start the stack: `./scripts/start.sh` (or `docker compose up -d --build`).
3. Open http://localhost:8080.

## Before changing anything

Read `AGENT.md` (the authoritative specification) and `AGENTS.md` (agent
instructions). Architectural decisions are fixed; changing them requires
explicit owner approval.

## Challenge conventions

- One primary objective / one vulnerability / one intended path / one flag per
  challenge.
- Each challenge lives in its own directory under `challenges/{web,linux}/`
  with its own `Dockerfile`, app code, and a player `README.md` that lists
  name, category, difficulty, points, description, objective, target, rules,
  and hints — never the solution or the flag.
- Flags come from compose env vars (`FLAG_*`), never hardcoded.
- Linux challenges: Alpine base, SSH access only via the platform terminal.
- Web challenges: no debug interfaces, no accidental extra vulnerabilities.

## Verification

Run `./scripts/test.sh`. A change is only done when:

- the stack builds and starts (`docker compose build && docker compose up -d`),
- the intended attack path works,
- correct flags are accepted and wrong flags rejected,
- Linux terminal auto-login works,
- the environment survives `docker compose down` + `docker compose up -d`.

## Git hygiene

- `.env`, secrets, and generated keys are gitignored — never commit them.
- Never commit real flags.
