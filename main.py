"""Write the fridge-authored dating profile line to the output directory.

The competition gate accepts UTF-8 text of 1 to 200 characters at
``/output/entry.txt``.  When the grader provides ``MAKEFUN_OUTPUT_DIR``
that directory is used instead, which also makes local testing possible
without touching the real ``/output``.
"""

import os
from pathlib import Path


# Draft line, written in the fridge's voice.  The joke maps three dating
# profile clichés onto evidence only a fridge would have: loyalty is the
# mystery container that never leaves, optimism is the aspirational kale,
# and preparedness is a surplus of condiments with nothing to put them on.
PROFILE_LINE = (
    "I'm their fridge and I vouch for them: loyal — that mystery container "
    "has outlasted two relationships; optimistic — wilted kale; prepared — "
    "three open mustards, zero actual food."
)


def main() -> None:
    """Write the single profile line, deterministically, as UTF-8."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PROFILE_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
