import os


class Config:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DB_PATH = os.environ.get("CTF_DB_PATH", "/data/ctf.db")
    SSH_PRIVATE_KEY = os.environ.get("SSH_PRIVATE_KEY", "/keys/ctf_id_ed25519")
    SSH_PUBLIC_KEY = os.environ.get("SSH_PUBLIC_KEY", "/keys/ctf_id_ed25519.pub")
    REQUIRED_FLAGS = [
        "FLAG_WEB01",
        "FLAG_WEB02",
        "FLAG_WEB03",
        "FLAG_LINUX01",
        "FLAG_LINUX02",
        "FLAG_LINUX03",
    ]
