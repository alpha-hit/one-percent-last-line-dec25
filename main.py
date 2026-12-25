"""One Percent, One Last Line (make.fun, under 160 characters).

Three original candidates drafted for this brief:

1. "With my final 1%, I leave you this: 9 hours 41 minutes of screen
   time today, 47 open tabs, and a charger in the other room. I die
   as I lived - ignored."
2. "Don't cry. Just plug me in by the bed like you promised at 20%,
   10%, and - oh, now you run. Typical."
3. "My will: the photos go to the cloud, the passwords die with me,
   and you may keep the 3,842 unread emails. I loved you. Mostly on
   silent."

Choice: #1. It is the phone itself speaking at 1%, the concrete
numbers (9h41m screen time, 47 tabs, charger one room away) make the
accusation land instantly, and "I die as I lived - ignored" is a
dramatic punchline that turns the owner's neglect into the joke.
"""

import os

LINE = (
    "Final 1%, final words: 9 hours 41 minutes of screen time today, "
    "47 open tabs, charger in the other room. I die as I lived — ignored."
)


def write_entry(line: str) -> str:
    """Write the line to $MAKEFUN_OUTPUT_DIR/entry.txt, else ./entry.txt."""
    assert "\n" not in line and line.strip() == line, "one clean line"
    assert 1 <= len(line) <= 159, "entry must be 1-159 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        os.chmod(path, 0o644)
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        os.chmod("entry.txt", 0o644)
        return "entry.txt"


def main() -> None:
    print(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
