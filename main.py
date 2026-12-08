"""Funniest CAPTCHA One-Liner entry.

Writes a single one-liner, spoken by the CAPTCHA itself to the human
trying to prove they are not a robot, to /output/entry.txt.
"""

import os

LINE = (
    "You missed one traffic light. The robots usually pass this "
    "on the first try \u2014 but please, take your time, human."
)


def main():
    text = LINE + "\n"
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    last_error = None
    for path in candidates:
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
