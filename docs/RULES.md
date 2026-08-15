# TCI CTF — Rules

## Player rules

- All flags are `TCI{...}`. One flag per challenge.
- Submit flags on the challenge page. The checker only answers `Correct` or
  `Wrong`.
- Attack the challenge targets only. Do not attack:
  - the platform (`localhost:8080`) other than flag submission,
  - other challenge containers,
  - the host machine,
  - the Docker host / Docker socket.
- Linux challenges are reached over SSH from your own terminal
  (`ssh player@localhost -p 2221` — ports 2221 / 2222 / 2223, password
  `playerctf!`). Reset a box any time from its challenge page.
- Everything required runs in containers; you do not need to install
  application dependencies on your machine (an SSH client is all you need).

## Project rules

- Private, internal platform. No public accounts, no cloud.
- No real flags in source, git, frontend, API responses, or logs.
- Challenge containers stay isolated from the platform and from each other.
- Fixed: project name `TCI CTF`, version `1.0`, entry port `8080`, challenge
  count `6`.
