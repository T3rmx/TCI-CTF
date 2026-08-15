import os


class Config:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DB_PATH = os.environ.get("CTF_DB_PATH", "/data/ctf.db")
    FLAG_HASHES = os.environ.get("FLAG_HASHES_FILE", "/hashes/flags.env")
    SSH_RESET_PRIVATE_KEY = os.environ.get(
        "SSH_RESET_PRIVATE_KEY", "/keys/ctf_reset_id_ed25519"
    )
    RESET_TIMEOUT = int(os.environ.get("RESET_TIMEOUT", "30"))
