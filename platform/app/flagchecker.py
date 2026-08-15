import hashlib

from .db import record_submission

_FLAG_HASHES = {}


def init_flag_hashes(path):
    """Load {challenge_id -> sha256 hex} from the flaggen hashes file."""
    global _FLAG_HASHES
    _FLAG_HASHES = {}
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, val = line.partition("=")
            if not key.startswith("FLAG_") or not key.endswith("_HASH"):
                continue
            cid = key[5:-5].lower()
            _FLAG_HASHES[cid] = val.strip().lower()


def expected_hash(challenge_id):
    return _FLAG_HASHES.get(challenge_id)


def verify(challenge_id, submitted):
    """Internal Flag Checker.

    Compares the SHA-256 of the submitted flag against the stored hash.
    Returns only "Correct" or "Wrong". Never reveals the expected flag,
    partial flags, or any hint useful for brute-forcing.
    """
    expected = expected_hash(challenge_id)
    if expected is None:
        return "Wrong"

    normalized = (submitted or "").strip()
    digest = hashlib.sha256(normalized.encode()).hexdigest()
    correct = digest == expected

    record_submission(challenge_id, correct)
    return "Correct" if correct else "Wrong"
