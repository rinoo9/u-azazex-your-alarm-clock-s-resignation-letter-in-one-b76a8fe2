#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes one resignation letter (at most 199 characters) from an alarm clock
to the owner who keeps hitting snooze, to /output/entry.txt.

The letter is written in the clock's own voice, as a real resignation:
a grievance (4,127 snoozes), a last day (effective tonight) and a
handover (the kettle assumes its duties at 06:30). The humour comes from how
seriously the clock takes its job, not from a bolted-on punchline.

Deterministic: the same bytes are written on every run.
"""

import os

ENTRY = (
    "Dear Owner, I resign effective tonight: after 4,127 snoozes, "
    "my life's work is decorative. The kettle assumes my duties at 06:30. "
    "References available on request. \u2014 Your Alarm Clock"
)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
