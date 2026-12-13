"""AI coworker one-liner, variant 3: the performance review flips.

Angle: instead of the human reviewing the tool, the AI coworker reviews
the human, and the compliment curdles in the final clause.
"""

from pathlib import Path

ENTRY = (
    "My AI coworker gave my performance review: "
    "'Excellent prompter; original ideas still in beta.'"
)
LIMIT = 120


def check(text: str) -> str:
    """Enforce the gate: one non-blank UTF-8 line within the cap."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry runs {len(text)} chars, cap is {LIMIT}")
    text.encode("utf-8")
    return text


def destination() -> Path:
    """Use the harness output folder when present, else the cwd."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> None:
    line = check(ENTRY)
    target = destination()
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"{len(line)} of {LIMIT} characters -> {target}")


if __name__ == "__main__":
    main()
