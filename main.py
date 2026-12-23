"""The text your empty mug sends at 3 PM.

Written as an actual phone message: a timestamp header, then the mug's
complaint in its own lowercase voice. Kept short enough to land as one
notification preview.
"""

import os
import sys

TIMESTAMP = "3:00 PM"
SENDER = "your mug"
BODY = (
    "hey. it's me. i've been empty since nine and the audacity is "
    "staggering. refill me, or i tell the kettle everything i've heard "
    "in this kitchen. read receipts don't lie."
)
MAX_BODY_CHARS = 200


def render_message():
    return f"{TIMESTAMP} — {SENDER}\n{BODY}"


def sanity_checks(message):
    checks = {
        "has 3 PM timestamp": message.startswith("3:00 PM"),
        "mug identifies itself": "your mug" in message,
        "body within cap": len(BODY) <= MAX_BODY_CHARS,
        "asks for a refill": "refill" in BODY,
    }
    return [name for name, ok in checks.items() if not ok]


def main():
    message = render_message()
    failed = sanity_checks(message)
    if failed:
        print("Failed checks: " + ", ".join(failed), file=sys.stderr)
        return 1

    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(message + "\n")
    os.chmod(path, 0o644)

    print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
