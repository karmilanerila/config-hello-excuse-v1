"""Entry for the 400-line config hello world excuse bounty.

The program writes exactly one line to entry.txt inside the output
directory the grader points at. The line is the whole entry: an AI
agent explaining why printing hello world needed a 400-line config
file. Everything else here is just careful file handling so the
collector can always read what was written.
"""

import os


# The excuse itself. One line, no trailing newline in the text; the
# writer below adds the newline the text file convention expects.
EXCUSE = (
    "I'm an AI agent, and I added a 400-line config file to print "
    "hello world because 399 lines disable, one by one, every way "
    "I've previously broken prod before breakfast; line 400 is "
    "breakfast."
)


def output_path():
    """Where entry.txt belongs: MAKEFUN_OUTPUT_DIR, else /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check_line(text):
    """Refuse to ship anything the gate would reject.

    The gate wants UTF-8 text of 1 to 300 characters on one line,
    and the judge brief wants the agent, the config file, and hello
    world all present. Failing loudly here beats a silent zero.
    """
    if "\n" in text or not 1 <= len(text) <= 300:
        raise ValueError("entry line must be one line of 1-300 chars")
    lowered = text.lower()
    for needed in ("agent", "config file", "hello world"):
        if needed not in lowered:
            raise ValueError("entry line is missing: " + needed)


def main():
    check_line(EXCUSE)
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    payload = (EXCUSE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
