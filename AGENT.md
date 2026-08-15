# TCI CTF — AGENTS.md

## Project Specification v1.0

This file is the authoritative specification for the TCI Team CTF project.

OpenCode MUST read and follow this file before making any changes to the project.

Do not override architectural decisions defined here unless explicitly instructed by the project owner.

---

# 1. Project Identity

## Project Name

`TCI CTF`

## Version

`1.0`

## Project Type

Private, internal, Docker-based Capture The Flag platform.

## Ownership

The project is designed exclusively for the:

`TCI Team`

This is NOT a public CTF platform.

The system must not be designed around:

- Public registration
- Public accounts
- Public competition hosting
- Public user management
- External authentication
- Cloud services

The primary deployment target is a controlled local or private environment.

---

# 2. Primary Goal

The purpose of TCI CTF is to improve the practical cybersecurity capabilities of TCI Team members.

The CTF focuses on:

- Web Security
- Linux Security
- Network Security
- Enumeration
- Vulnerability discovery
- Exploitation
- Privilege Escalation
- Traffic Analysis
- Authentication
- Authorization
- Security problem solving

The CTF must provide realistic but intentionally vulnerable environments.

The infrastructure running the challenges must remain secure and isolated.

Core principle:

```text
Vulnerable Challenges
        +
Secure Infrastructure
        =
Controlled Cybersecurity Training
```

---

# 3. Core Architecture

The project MUST use:

```text
Docker
Docker Compose
```

Everything required to run the CTF platform must be containerized.

The player must NOT need to install application dependencies on the host.

The player only needs:

```text
Git
Docker
Docker Compose
```

The player's security tools remain on the host operating system.

---

# 4. Supported Host Operating Systems

The project must work from:

```text
Kali Linux
Fedora
Ubuntu
Debian
Arch Linux
Other modern Linux distributions supporting Docker
```

Kali Linux is an intended player environment.

However, the project MUST NOT depend on:

- Kali-specific paths
- Kali-specific package names
- Kali-only commands
- Kali-only configuration

The Docker environment must remain portable.

---

# 5. Player Workflow

The complete player workflow must be:

```text
git clone
      ↓
cd team-ctf
      ↓
docker compose up -d
      ↓
http://localhost:8080
      ↓
CTF Dashboard
      ↓
Choose Challenge
      ↓
Attack Target
      ↓
Find Flag
      ↓
Submit Flag
      ↓
Flag Checker
      ↓
Correct / Wrong
```

Linux challenges add a step:

```text
Open Challenge
      ↓
Web Terminal (in-browser SSH)
      ↓
Enumeration / Privilege Escalation
      ↓
Find Flag
```

The deployment process should require no manual application installation.

---

# 6. Single Entry Point

The primary public interface MUST be:

```text
http://localhost:8080
```

The player should interact with the CTF through this interface.

Do not require the player to manually manage a collection of arbitrary host ports for the platform UI.

The platform may internally route traffic to challenge services.

---

# 7. CTF Platform

The CTF Platform is the main application.

Container/service name:

```text
ctf-platform
```

The platform is responsible for:

```text
Dashboard
Challenge List
Challenge Information
Flag Submission
Flag Validation
Scoring
SQLite database
```

The Flag Checker is NOT a separate container.

The Flag Checker is an internal module/service of the CTF Platform.

---

# 8. Platform Architecture

The authoritative architecture is:

```text
                         localhost:8080
                               │
                               ▼
                    ┌────────────────────┐
                    │    CTF Platform    │
                    │                    │
                    │    Dashboard       │
                    │    Challenges      │
                     │    Flag Checker    │
                     │    Scoring         │
                     │    SQLite          │
                     │    SSH Terminal    │
                     └─────────┬──────────┘
                               │
                 ┌─────────────┼───────────────┐
                 │             │               │
                 ▼             ▼               ▼
              WEB CTF       LINUX CTF    SSH Terminal
                 │             │         proxy (only path
            ┌────┼────┐   ┌────┼────┐     into Linux
            ▼    ▼    ▼   ▼    ▼    ▼     containers)
           W01  W02  W03  L01  L02  L03
```

The platform is the central application.

Challenges remain isolated services.

Linux challenge containers are reachable ONLY through the platform's in-browser SSH terminal; they expose no host ports.

---

# 9. Flag Checker Architecture

The Flag Checker MUST be implemented inside the CTF Platform.

Conceptually:

```text
Player
   │
   │ TCI{...}
   ▼
CTF Platform
   │
   ▼
Flag Checker
   │
   ├── Correct
   │
   └── Wrong
```

The Flag Checker MUST NOT expose valid flags.

It must only return the result of validation.

The frontend must never contain the real flags.

The browser must never receive the complete list of valid flags.

---

# 10. SQLite

Version 1.0 uses SQLite for platform state.

SQLite belongs to the CTF Platform.

Conceptually:

```text
ctf-platform
     │
     └── SQLite
          ├── challenges
          ├── flags
          ├── submissions
          └── scores
```

The database must remain internal to the platform.

Do not expose SQLite through HTTP.

Do not provide direct database access to players.

Do not expose the database file through static files.

---

# 11. Flag System

All flags MUST use:

```text
TCI{...}
```

Example:

```text
TCI{example_flag}
```

The example above is only a development example.

Real flags must not be committed to Git.

---

# 12. Runtime Flags

Flags should be generated or injected during deployment/runtime.

The system must avoid hardcoding production flags into public source files.

Do not create a repository structure where real flags are stored as:

```text
flag.txt
```

inside the challenge source.

The implementation may use:

- Environment variables
- Runtime generation
- Secure initialization
- Internal platform configuration

The final implementation must ensure that flags are not accidentally exposed through:

- Frontend JavaScript
- HTML
- API responses
- Logs
- Docker metadata
- Source code
- Public configuration
- Error messages

---

# 13. Flag Validation

When a player submits:

```text
TCI{something}
```

the platform must:

1. Identify the challenge.
2. Normalize the submission if appropriate.
3. Validate the flag.
4. Return only success/failure information.
5. Record a successful submission.
6. Update score when appropriate.

Expected responses:

```text
Correct
```

or:

```text
Wrong
```

Do not return:

```text
Expected flag: TCI{...}
```

Do not reveal partial flag information.

Do not provide useful feedback for brute-force guessing.

---

# 14. Flag Database Security

The flag table must never be directly accessible by the player.

The platform backend is the only component that should validate flags against the database.

Challenge containers should not receive the entire flag database.

Challenges should only contain or receive the flag required for their own challenge.

---

# 15. Challenge Count

Version 1.0 contains exactly:

```text
3 Web
3 Linux
```

Total:

```text
6 Challenges
```

---

# 16. Challenge Structure

The project must organize challenges as:

```text
challenges/
├── web/
│   ├── 01-sqli/
│   ├── 02-idor/
│   └── 03-file-upload/
│
├── linux/
│   ├── 01-enumeration/
│   ├── 02-privesc/
│   └── 03-advanced/
```

Each challenge is independently containerized.

Linux challenges use an Alpine (BusyBox) base image.

There are no Network challenges in Version 1.0.

---

# 17. Web Challenges

## Web 01 — SQL Injection

Category:

```text
Web
```

Difficulty:

```text
Easy
```

Primary vulnerability:

```text
SQL Injection
```

Learning objectives:

- Input analysis
- SQL injection
- Authentication bypass
- SQL query manipulation

Preferred technology:

```text
Python
Flask
SQLite
HTML
```

The vulnerability must be intentional.

The intended exploitation path must be deterministic.

---

# 18. Web 02 — IDOR

Category:

```text
Web
```

Difficulty:

```text
Easy → Medium
```

Primary vulnerability:

```text
IDOR / Broken Access Control
```

Learning objectives:

- Authorization testing
- Object manipulation
- Access control analysis
- HTTP request analysis

Preferred technology:

```text
Python
Flask
SQLite
```

The player should need to manipulate an object reference or equivalent authorization boundary.

---

# 19. Web 03 — File Upload

Category:

```text
Web
```

Difficulty:

```text
Medium
```

Primary vulnerability:

```text
Unrestricted / Improper File Upload
```

Learning objectives:

- File upload analysis
- Validation weaknesses
- Server-side file handling
- Web exploitation

The challenge must remain isolated inside its container.

The intended exploitation path must be deterministic.

---

# 20. Linux Challenges

Three Linux challenges are required.

They must progressively increase in difficulty.

Linux challenges run on an Alpine (BusyBox) base image and are accessed ONLY through the
platform's in-browser SSH terminal (see "SSH Terminal" section). Each Linux container:

```text
Alpine base
openssh-server (dropbear not required)
Platform public key in authorized_keys
Runtime flag file written by the entrypoint
No host ports exposed
```

---

## Linux 01 — Enumeration

Focus:

```text
Linux Enumeration
```

Potential concepts:

- Users
- Files
- Permissions
- Processes
- Services
- Environment
- Configuration

The initial user must not immediately have access to the final flag.

---

## Linux 02 — Privilege Escalation

Focus:

```text
Linux Privilege Escalation
```

Possible techniques:

- SUID
- sudo misconfiguration
- File permissions
- PATH manipulation
- Service misconfiguration

The challenge must have a clear intended privilege escalation path.

Do not depend on exploiting the host kernel.

---

## Linux 03 — Advanced Linux

Focus:

```text
Enumeration
+
Initial Access
+
Privilege Escalation
+
Flag Discovery
```

The challenge should require more reasoning than Linux 01 and Linux 02.

---

# 21. SSH Terminal

Linux challenges are accessed through an in-browser SSH terminal provided by the platform.

There are no Network challenges in Version 1.0.

## 21.1 Terminal Architecture

```text
Player Browser
      │
      │ WebSocket
      ▼
CTF Platform (terminal endpoint)
      │
      │ paramiko SSH (auto-login, key-based)
      ▼
Linux Challenge Container (openssh-server)
```

## 21.2 Terminal Requirements

```text
[ ] Terminal tab in the challenge page for every Linux challenge
[ ] Browser terminal (xterm.js or equivalent)
[ ] WebSocket connection from browser to the platform
[ ] Platform connects to the Linux container over the internal network
[ ] Key-based auto-login using a platform-held private key
[ ] No password is ever shown to or required from the player
[ ] No host port is exposed for Linux challenge SSH
[ ] The platform private key never leaves the platform
[ ] Terminal cannot reach platform internals or other containers beyond its own
```

## 21.3 Key Management

```text
Platform
   ├── private key (secrets volume / injected at runtime)
   └── connects to each Linux container as a low-privilege account

Linux Container
   └── ~/.ssh/authorized_keys  (platform public key)
```

Keys are generated at build/runtime; the private key is never committed to git.

## 21.4 Terminal Isolation

Linux containers run a container-local egress firewall (iptables, `NET_ADMIN`
capability only) so the player shell cannot open new connections to the platform,
web challenges, or other Linux challenges:

```text
iptables -P INPUT DROP
iptables -P FORWARD DROP
iptables -P OUTPUT DROP
INPUT : loopback, ESTABLISHED/RELATED, sshd tcp/22 (platform inbound)
OUTPUT: loopback, ESTABLISHED/RELATED (SSH replies only)
```

This keeps the single dedicated `ctf-network` while guaranteeing the terminal
cannot reach platform internals, the flag database, or other challenge containers.
`NET_ADMIN` is held only by root processes inside the container (entrypoint), never
by the unprivileged `player` account.

---

# 22. Player Security Tools

The CTF does not provide an Attack Machine.

Players use tools installed on their own operating system.

Examples:

```text
Nmap
Burp Suite
Wireshark
curl
ffuf
Netcat
SSH
Python
tcpdump
```

Tools depend on the challenge.

The Docker environment provides the target.

---

# 23. Challenge Isolation

Each challenge must remain isolated.

Example:

```text
web01
web02
web03

linux01
linux02
linux03
```

Compromising one challenge must not automatically compromise another.

The player must not be able to access:

- Host filesystem
- Docker socket
- Platform database
- Other challenge containers
- Platform secrets

through an unintended path.

---

# 24. Docker Security

By default, containers MUST NOT use:

```text
privileged: true
```

Docker socket:

```text
/var/run/docker.sock
```

Host network:

```text
network_mode: host
```

Host filesystem mounts.

Host PID namespace.

Unnecessary Linux capabilities.

Containers should run as non-root whenever practical.

The project must follow least privilege.

---

# 25. Network Isolation

Use a dedicated Docker network.

Concept:

```text
ctf-network
```

Challenge communication must be explicitly controlled.

Do not give every challenge unrestricted access to every other service.

The CTF Platform may communicate with the challenge services where required.

The platform must remain protected from challenge compromise.

---

# 26. Internet Access

Challenges should not require unrestricted Internet access.

If a challenge does not need Internet connectivity, it should not have it.

Do not depend on external APIs or services for normal operation.

The CTF must remain functional offline after the required Docker images/dependencies are available.

---

# 27. Repository Structure

The expected structure is:

```text
team-ctf/
│
├── AGENTS.md
├── README.md
├── docker-compose.yml
├── .gitignore
├── LICENSE
│
├── platform/
│   ├── Dockerfile
│   ├── app/
│   └── ...
│
├── challenges/
│   ├── web/
│   │   ├── 01-sqli/
│   │   ├── 02-idor/
│   │   └── 03-file-upload/
│   │
│   └── linux/
│       ├── 01-enumeration/
│       ├── 02-privesc/
│       └── 03-advanced/
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── RULES.md
│   ├── AUTHORS.md
│   └── CONTRIBUTING.md
│
└── scripts/
    ├── build.sh
    ├── start.sh
    ├── stop.sh
    └── test.sh
```

Do not create unnecessary directories.

Do not create a monolithic challenge application.

---

# 28. Docker Compose

The root:

```text
docker-compose.yml
```

is the primary deployment configuration.

Expected startup:

```bash
docker compose up -d --build
```

Expected shutdown:

```bash
docker compose down
```

Logs:

```bash
docker compose logs -f
```

Status:

```bash
docker compose ps
```

The platform must be available at:

```text
http://localhost:8080
```

---

# 29. Host Port Policy

The CTF Platform uses:

```text
8080
```

as the main host entry point.

Do not change this port without explicit approval.

Challenge services should preferably use internal Docker networking and controlled routing instead of exposing many arbitrary host ports.

Web challenges are directly attacked from the host (curl/Burp), so they expose fixed host ports:

```text
Web 01 (sqli)        → host port 8001
Web 02 (idor)        → host port 8002
Web 03 (file-upload) → host port 8003
```

Linux challenges expose NO host ports. They are reachable only through the platform's SSH terminal.

If a challenge genuinely requires a different host access path, document the reason.

---

# 30. Host Compatibility

Do not assume:

```text
/home/<user>
/opt/team-ctf
/root/...
```

or any other specific host path.

Do not require modification of host configuration.

Do not require Kali-specific setup.

---

# 31. Dependencies

Dependencies belong inside containers.

The host should not need:

```text
Python
Node.js
PHP
Flask
FastAPI
```

installed manually.

Prefer simple technologies.

Do not introduce:

- Kubernetes
- Redis
- PostgreSQL
- MySQL
- Firebase
- Cloud services

unless explicitly approved and genuinely required.

SQLite is the default database.

---

# 32. Challenge Design Principle

Every challenge should have:

```text
One primary learning objective
+
One primary vulnerability/technique
+
One intended attack path
+
One flag
```

Do not accidentally introduce unrelated vulnerabilities.

An SQLi challenge should not accidentally expose:

- `.git`
- debug consoles
- unrestricted file reads
- hardcoded credentials
- arbitrary command execution

unless explicitly intended.

---

# 33. Challenge Documentation

Every challenge must contain player-facing documentation.

Required information:

```text
Name
Category
Difficulty
Points
Description
Objective
Target
Rules
Hints
```

Do not include:

```text
Solution
Real Flag
Exploit Payload
Internal Credentials
```

unless intentionally provided as part of the challenge.

---

# 34. Solutions / Writeups

Player-facing challenge directories must not contain solutions.

Future writeups may be stored under:

```text
docs/writeups/
```

or another private location.

Writeups must not be exposed through the player interface.

---

# 35. Scoring

Version 1.0 uses simple scoring.

Default:

```text
Easy   = 100
Medium = 200
Hard   = 300
```

Initial challenges:

```text
Web 01 = 100
Web 02 = 100
Web 03 = 200

Linux 01 = 100
Linux 02 = 200
Linux 03 = 300
```

Total:

```text
1000 points
```

Do not implement unnecessary competitive ranking features in Version 1.0.

---

# 36. OpenCode Role

OpenCode is the project's primary implementation agent.

OpenCode must:

```text
Read Specification
      ↓
Analyze Repository
      ↓
Implement
      ↓
Build
      ↓
Run
      ↓
Test
      ↓
Exploit Test
      ↓
Security Check
      ↓
Document
```

OpenCode must implement requested functionality instead of merely describing it.

---

# 37. OpenCode — Allowed Actions

OpenCode may:

- Create files
- Modify files
- Create Dockerfiles
- Modify Docker Compose
- Write Python
- Write Bash
- Write HTML/CSS
- Build challenges
- Build Docker images
- Start containers
- Stop containers
- Inspect logs
- Run tests
- Execute commands inside project containers
- Fix build errors
- Fix runtime errors
- Update documentation
- Add required challenge dependencies

---

# 38. OpenCode — Forbidden Actions

OpenCode MUST NOT:

- Change the architecture without approval
- Change `localhost:8080`
- Change project name
- Change Version 1.0
- Delete challenges
- Remove challenge isolation
- Change the Flag Checker architecture
- Move the Flag Checker into another service without approval
- Make the project public
- Add public authentication
- Add cloud dependencies
- Add Firebase
- Add external APIs without approval
- Add real secrets
- Commit real flags
- Expose flags through frontend code
- Use privileged containers
- Mount Docker socket
- Use host networking
- Mount host filesystem
- Add unnecessary dependencies
- Introduce Kubernetes
- Introduce unnecessary infrastructure

---

# 39. Architecture Change Rule

If OpenCode encounters a requirement that conflicts with this specification:

```text
STOP
   ↓
Identify the conflict
   ↓
Explain the conflict
   ↓
Ask for approval
```

OpenCode must not silently change architectural decisions.

For small implementation details that do not affect architecture, OpenCode may choose the simplest reasonable solution.

---

# 40. No Fake Completion

OpenCode must never claim successful implementation without verification.

Do not claim:

```text
Build successful
```

unless the build was actually executed.

Do not claim:

```text
Challenge works
```

unless the challenge was actually tested.

Do not claim:

```text
Flag checker works
```

unless both correct and incorrect submissions were tested.

---

# 41. Build Testing

The minimum integration test is:

```bash
docker compose build
docker compose up -d
docker compose ps
docker compose logs
```

Then verify:

```text
CTF Platform starts
localhost:8080 works
All required services start
Challenges are reachable
```

---

# 42. Flag Testing

For every challenge:

```text
Start Challenge
      ↓
Perform Intended Attack
      ↓
Obtain Flag
      ↓
Submit Flag
      ↓
Flag Checker
      ↓
Correct
```

Then:

```text
Submit Wrong Flag
      ↓
Flag Checker
      ↓
Wrong
```

The checker must not leak useful information about the valid flag.

---

# 43. Restart Testing

The entire environment must survive:

```bash
docker compose down
```

followed by:

```bash
docker compose up -d
```

without requiring manual repair.

---

# 44. Security Verification

Before Version 1.0 is considered complete, verify:

```text
[ ] No privileged containers
[ ] No Docker socket
[ ] No host filesystem mounts
[ ] No host networking
[ ] No unnecessary capabilities
[ ] No real secrets
[ ] No production flags in Git
[ ] No exposed SQLite database
[ ] No flag leakage through frontend
[ ] No flag leakage through logs
[ ] No unnecessary exposed ports
[ ] No development debug interfaces
[ ] No Linux challenge host port exposed (SSH terminal only)
[ ] Platform private key never leaves the platform
[ ] Terminal cannot reach platform internals or other challenge containers
[ ] Challenge isolation works
[ ] Platform is protected from challenge compromise
```

---

# 45. Definition of Done — Challenge

A challenge is complete only when:

```text
[ ] Dockerfile exists
[ ] Container builds
[ ] Container starts
[ ] Target is reachable
[ ] README exists
[ ] Category exists
[ ] Difficulty exists
[ ] Points exist
[ ] Intended vulnerability exists
[ ] Intended attack path works
[ ] Runtime flag works
[ ] Flag can be obtained
[ ] Correct flag is accepted
[ ] Wrong flag is rejected
[ ] No trivial unintended flag exposure exists
[ ] Isolation is verified
[ ] Restart works
[ ] (Linux only) terminal connects and executes commands
[ ] (Linux only) flag file is root-owned until the intended path
```

---

# 46. Definition of Done — Platform

The platform is complete only when:

```text
[ ] localhost:8080 works
[ ] Dashboard works
[ ] Challenge list works
[ ] Web challenges listed
[ ] Linux challenges listed
[ ] Challenge information works
[ ] Flag submission works
[ ] Internal Flag Checker works
[ ] SQLite works
[ ] Scoring works
[ ] Wrong flags rejected
[ ] Real flags not exposed
[ ] Linux challenge terminal works (WebSocket + SSH auto-login)
[ ] Docker Compose works
[ ] Restart works
```

---

# 47. Definition of Done — v1.0

Version 1.0 is complete only when:

```text
[ ] TCI-only
[ ] Project name = TCI CTF
[ ] Version = 1.0
[ ] Docker architecture
[ ] Docker Compose
[ ] localhost:8080
[ ] CTF Platform
[ ] Internal Flag Checker
[ ] SQLite
[ ] Runtime Flag System
[ ] 3 Web Challenges
[ ] 3 Linux Challenges
[ ] Linux challenges on Alpine base
[ ] In-browser SSH terminal
[ ] Kali compatible
[ ] Generic Linux compatible
[ ] Challenge isolation
[ ] Documentation
[ ] OpenCode rules
[ ] Build tests
[ ] Runtime tests
[ ] Exploitation tests
[ ] Security verification
```

---

# 48. Implementation Order

OpenCode should implement Version 1.0 in this order.

## Phase 1 — Foundation

```text
Repository
AGENTS.md
README.md
.gitignore
Directory structure
```

## Phase 2 — CTF Platform

```text
Platform application
Dashboard
Challenge listing
Challenge pages
localhost:8080
```

## Phase 3 — Flag System

```text
SQLite
Challenge records
Flag records
Submission records
Internal Flag Checker
Scoring
```

## Phase 4 — Docker Infrastructure

```text
Platform Dockerfile
Challenge Dockerfiles
Docker Compose
Dedicated CTF network
Isolation
```

## Phase 5 — Web Challenges

```text
Web 01 — SQL Injection
Web 02 — IDOR
Web 03 — File Upload
```

## Phase 6 — Linux Challenges

```text
Linux 01 — Enumeration
Linux 02 — Privilege Escalation
Linux 03 — Advanced Linux
Alpine base images
SSH keys (platform public key in authorized_keys)
Runtime flag file via entrypoint
```

## Phase 7 — SSH Terminal

```text
Browser terminal (xterm.js)
WebSocket endpoint
paramiko SSH proxy
Auto-login
```

## Phase 8 — Testing

```text
Build
Run
Exploit
Flag Validation
Isolation
Restart
Security
```

## Phase 9 — Documentation

```text
README
Architecture
Rules
Authors
Contributing
Challenge Documentation
Terminal Usage
```

---

# 49. Future Versions

Version 1.0 must remain focused.

Future versions may introduce:

```text
Team accounts
Authentication
Advanced scoreboard
Hints system
Admin interface
Dynamic challenge management
Challenge health monitoring
Advanced analytics
Competition mode
Writeups
Network challenges
```

These features are NOT part of Version 1.0.

OpenCode must not implement them unless explicitly requested.

---

# 50. Final Principle

The project must remain:

```text
Private
Simple
Portable
Reproducible
Isolated
Testable
Educational
Maintainable
```

The fundamental architecture is:

```text
                     TCI CTF v1.0

                     localhost:8080
                            │
                            ▼
                 ┌─────────────────────┐
                 │    CTF PLATFORM     │
                 │                     │
                 │ Dashboard           │
                 │ Challenges          │
                 │ Flag Checker        │
                 │ Scoring             │
                 │ SQLite              │
                 │ SSH Terminal        │
                 └──────────┬──────────┘
                            │
             ┌──────────────┼──────────────┐
             │              │              │
             ▼              ▼              ▼
          WEB CTF        LINUX CTF     SSH Terminal
             │              │         (into Linux
          W01 W02 W03    L01 L02 L03   containers)
```

The player experience must always remain:

```text
git clone
      ↓
docker compose up -d
      ↓
localhost:8080
      ↓
Choose Challenge
      ↓
Attack
      ↓
Find Flag
      ↓
Submit Flag
      ↓
Correct / Wrong
```

This is the authoritative specification for TCI CTF v1.0.