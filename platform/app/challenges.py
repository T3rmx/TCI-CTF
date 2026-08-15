CHALLENGES = {
    "web01": {
        "name": "SQL Injection",
        "category": "Web",
        "difficulty": "Easy",
        "points": 100,
        "kind": "web",
        "description": (
            "The team login portal validates credentials with an old and sloppy "
            "SQL query. Can you get in without knowing anyone's password?"
        ),
        "objective": "Bypass authentication and retrieve the flag from the dashboard.",
        "target": "http://localhost:8001",
        "rules": "Single flag. The checker only accepts TCI{...} flags.",
        "hints": [
            "Test the login form for unusual characters in the username field.",
            "Think about how a single quote might break a WHERE clause.",
            "' OR 1=1 -- is the classic escape.",
        ],
    },
    "web02": {
        "name": "IDOR",
        "category": "Web",
        "difficulty": "Easy-Medium",
        "points": 100,
        "kind": "web",
        "description": (
            "The shared notes service checks that you are logged in, but it does not "
            "check that the notes you view are yours."
        ),
        "objective": "Read another user's private note that contains the flag.",
        "target": "http://localhost:8002",
        "rules": "Use the provided test account. Single flag.",
        "hints": [
            "Log in with the test account alice / Password123!.",
            "Watch the URL while you browse your own notes.",
            "Try changing the user identifier to view someone else's notes.",
        ],
    },
    "web03": {
        "name": "File Upload",
        "category": "Web",
        "difficulty": "Medium",
        "points": 200,
        "kind": "web",
        "description": (
            "A report preview service lets you upload documents and renders them as "
            "HTML. The upload filter looks easy to trick."
        ),
        "objective": "Exploit the upload/render feature to read the server-side flag file.",
        "target": "http://localhost:8003",
        "rules": "Flag file is /app/flag.txt on the challenge server. Single flag.",
        "hints": [
            "The upload only checks the file extension.",
            "Reports are rendered as templates server-side.",
            "Jinja2 template payloads can access Python internals.",
        ],
    },
    "linux01": {
        "name": "Enumeration",
        "category": "Linux",
        "difficulty": "Easy",
        "points": 100,
        "kind": "linux",
        "host": "linux01",
        "user": "player",
        "ssh_port": 2221,
        "password": "playerctf!",
        "description": (
            "You land in a small Alpine box as a low-privilege user. Someone left "
            "credentials lying around. Time to look carefully."
        ),
        "objective": "Enumerate the system, find another user's credentials, and read their flag.",
        "target": "ssh player@localhost -p 2221",
        "rules": "Connect over SSH, then attack. Single flag. Reset the box on this page between attempts.",
        "hints": [
            "Start with /etc/passwd to list users.",
            "Loose config files often hold secrets — check /etc and /opt.",
            "Environment variables of running services are worth a look.",
        ],
    },
    "linux02": {
        "name": "Privilege Escalation",
        "category": "Linux",
        "difficulty": "Medium",
        "points": 200,
        "kind": "linux",
        "host": "linux02",
        "user": "player",
        "ssh_port": 2222,
        "password": "playerctf!",
        "description": (
            "You have a limited user account on this box. Your sysadmin has granted "
            "a slightly-too-powerful sudo right."
        ),
        "objective": "Abuse the sudo misconfiguration to read the root-owned flag.",
        "target": "ssh player@localhost -p 2222",
        "rules": "Connect over SSH, then attack. Single flag. Reset the box on this page between attempts.",
        "hints": [
            "Check what you can run with elevated privileges.",
            "GTFOBins lists standard escapes for common binaries.",
            "find can read files when run as root.",
        ],
    },
    "linux03": {
        "name": "Advanced Linux",
        "category": "Linux",
        "difficulty": "Hard",
        "points": 300,
        "kind": "linux",
        "host": "linux03",
        "user": "player",
        "ssh_port": 2223,
        "password": "playerctf!",
        "description": (
            "A full attack chain: enumerate, find an overlooked writable area, and "
            "abuse a scheduled task that runs as root."
        ),
        "objective": "Escalate to root via a misconfigured cron job and read the flag.",
        "target": "ssh player@localhost -p 2223",
        "rules": "Connect over SSH, then attack. Single flag. Reset the box on this page between attempts.",
        "hints": [
            "List scheduled jobs — crontabs can leak scripts.",
            "Check directory ownership, not just file permissions.",
            "Root runs scripts from /opt/scripts every minute.",
        ],
    },
}
