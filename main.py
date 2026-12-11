"""Entry for make.fun bounty "Your Session Has Expired" ($10, free).

Writes one line — the expired-session notice rewritten to hurt — to
/output/entry.txt. The gate allows 1-199 UTF-8 characters.
"""

LINE = (
    "Your session has expired: for your security we have forgotten you "
    "completely, but your unsaved form remembers everything, so log in "
    "again and watch it vanish."
)


def check_line(text):
    """Guard the bounty gate: one line, 1-199 chars, not blank."""
    assert text.strip(), "line must not be blank"
    assert len(text) <= 199, f"line too long: {len(text)} chars"
    assert "\n" not in text, "exactly one line"
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    import os

    line = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
