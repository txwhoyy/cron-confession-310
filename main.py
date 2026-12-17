"""Cron Job Confessions entry: one 140-character excuse, written to /output/entry.txt."""

import os

ENTRY = (
    "The 03:17 backup job swore it ran; the empty folder, timestamped March, "
    "testified otherwise in front of the whole on-call rota."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be exactly one line")
    if any(ord(char) < 32 or ord(char) == 127 for char in ENTRY):
        raise ValueError("entry must not contain tabs or control characters")
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading or trailing whitespace")

    # Exactly one terminating newline, never zero and never a blank line.
    payload = ENTRY + "\n"

    os.makedirs("/output", exist_ok=True)
    try:
        # The grader must also be able to traverse the directory itself.
        os.chmod("/output", 0o755)
    except PermissionError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
