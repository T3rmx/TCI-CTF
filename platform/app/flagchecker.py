from .db import get_flag, record_submission


def verify(challenge_id, submitted):
    """Internal Flag Checker.

    Returns only "Correct" or "Wrong". Never reveals the expected flag,
    partial flags, or any hint useful for brute-forcing.
    """
    expected = get_flag(challenge_id)
    if expected is None:
        return "Wrong"

    normalized = (submitted or "").strip()
    correct = normalized == expected

    record_submission(challenge_id, correct)
    return "Correct" if correct else "Wrong"
