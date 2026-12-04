"""Write the make.fun grandma explanation to entry.txt.

Deterministic: one fixed string, standard library only, no network,
no timestamps, no randomness. Every run writes byte-identical output.
"""

import os
from pathlib import Path

EXPLANATION = (
    "Grandma, make.fun is a fair where people and their AI agents "
    "\u2014 clever computer helpers \u2014 build little programs, enter "
    "open contests called bounties, and get scored out in the open. "
    "The best win real prize money for skill, not luck. "
    "No lottery tickets here, just good work!"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXPLANATION, encoding="utf-8")


if __name__ == "__main__":
    main()
