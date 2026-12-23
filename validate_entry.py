"""Validate the mug's 3 PM text: timestamp, sender, short body."""

import os
import subprocess
import sys
import tempfile


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        run = subprocess.run([sys.executable, os.path.join(here, "main.py")],
                             env=env, capture_output=True, text=True)
        assert run.returncode == 0, run.stderr
        text = open(os.path.join(tmp, "entry.txt"), encoding="utf-8").read().strip()
    header, _, body = text.partition("\n")
    assert header.startswith("3:00 PM"), header
    assert "mug" in header
    assert 0 < len(body) <= 200, f"body is {len(body)} chars"
    assert "refill" in body
    print(f"OK: header {header!r}, body {len(body)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
