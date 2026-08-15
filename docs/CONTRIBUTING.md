# TCI CTF — Contributing

## Setup

1. Start the stack: `./scripts/start.sh` (or `docker compose up -d --build`).
   `start.sh` creates `.env` with session secrets if needed; flags are
   generated automatically by the `ctf-flaggen` container on first start.
2. Open http://localhost:8080.

## Challenge conventions

- One primary objective / one vulnerability / one intended path / one flag per
  challenge.
- Each challenge lives in its own directory under `challenges/{web,linux}/`
  with its own `Dockerfile`, app code, and a player `README.md` that lists
  name, category, difficulty, points, description, objective, target, rules,
  and hints — never the solution or the flag.
- Real flags never come from `.env` or compose env. Web challenges read their
  flag from the read-only `/flag` volume; Linux challenges copy it via their
  entrypoint. Only SHA-256 hashes are stored (`ctf-hashes` volume) and checked.
- Linux challenges: Alpine base, player SSH over published host ports
  (2221-2223) with password auth, key-only root SSH for the platform's reset
  script, and the `fw.sh` egress firewall must stay intact. Any change to a
  Linux image should keep `reset.sh` able to restore the pristine state.
- Web challenges: no debug interfaces, no accidental extra vulnerabilities.

## Verification

Run `./scripts/test.sh`. A change is only done when:

- the stack builds and starts (`docker compose build && docker compose up -d`),
- the intended attack path works,
- correct flags are accepted and wrong flags rejected,
- player SSH over the published Linux ports works and the reset endpoint
  restores a challenge,
- the environment survives `docker compose down` + `docker compose up -d`.

## Git hygiene

- `.env`, secrets, and generated keys are gitignored — never commit them.
- Never commit real flags. Never print real flags in logs or scripts.
