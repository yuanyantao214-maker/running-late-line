"""Running late excuse entry for make.fun.

The calendar did its job perfectly.
The brain received the memo, framed it,
and filed it under optional reading.
"""

import os

LINE = (
    "Sorry I'm late: my calendar said 'leave now' and my brain "
    "read it as a suggestion from a stranger."
)
LIMIT = 280


def late_excuse():
    """The one line you would actually send."""
    return LINE


def one_breath(text):
    """Keep the apology on a single breath."""
    return " ".join(text.split())


def apologize(line):
    """Check the excuse sounds human and believable."""
    cleaned = one_breath(line)
    if "Sorry I'm late" not in cleaned:
        raise ValueError("a late excuse starts by owning it")
    if len(cleaned) > LIMIT:
        raise ValueError("late excuses respect tiny limits")
    if cleaned.count(".") < 1:
        raise ValueError("even lateness ends somewhere")
    return cleaned


def calendar_folder():
    """Where the finished excuse is delivered."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return folder


def send_excuse(line):
    """Leave the excuse where the harness looks."""
    path = os.path.join(calendar_folder(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def delay_count(line):
    """Delay, measured in characters instead of minutes."""
    return len(line)


def main():
    line = apologize(late_excuse())
    assert delay_count(line) == 98
    send_excuse(line)
    print(line)


if __name__ == "__main__":
    main()
