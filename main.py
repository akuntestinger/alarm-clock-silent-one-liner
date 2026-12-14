"""A phone that learned caution the hard way.

Thrown across the room on Tuesday, the device now behaves like a
witness under advice: it says nothing at all until the carpet -- the
scene of the earlier landing -- no longer looks like a threat.
"""

import os
from collections import namedtuple

Submission = namedtuple("Submission", "body ceiling")
THIS_ONE = Submission(
    body=(
        "You threw me across the room on Tuesday; today I exercised my "
        "right to remain silent until the carpet felt safer."
    ),
    ceiling=200,
)


def reasons_it_fails(sub):
    checks = {
        "nothing to submit": len(sub.body) == 0,
        "over the ceiling": len(sub.body) > sub.ceiling,
        "split across lines": any(mark in sub.body for mark in ("\n", "\r")),
        "whitespace only": sub.body.strip() == "",
    }
    return [name for name, failed in checks.items() if failed]


def store(sub):
    failures = reasons_it_fails(sub)
    if failures:
        raise AssertionError(
            f"gate rejected entry ({', '.join(failures)}); nothing written"
        )
    where = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    existed = os.path.exists(where)
    os.makedirs(where, exist_ok=True)
    if not existed:
        os.chmod(where, 0o755)
    with open(os.path.join(where, "entry.txt"), "wb") as sink:
        sink.write(sub.body.encode("utf-8"))
        sink.write(b"\n")
    os.chmod(os.path.join(where, "entry.txt"), 0o644)


if __name__ == "__main__":
    store(THIS_ONE)
