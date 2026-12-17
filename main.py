"""Houseplant's One-Line Complaint: Comedy Sprint.

Joke mechanic: the plant files a deadpan one-star hotel review of its
own home. The review format gives it wounded dignity instead of a
generic plea, "seven days, no water service" makes the week of neglect
the complaint itself, and the closing image -- the owner strolling
past daily, sipping from their own bottle -- lands the laugh on a
specific, visual betrayal rather than an explanation or a plant pun.
"""

import os

LINE = "One star: seven days, no water service, and you stroll past me daily sipping from your own bottle."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
