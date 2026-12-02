# One-line slogan for make.fun — the whole entry is this script.
#
# Usage:
#   python3 main.py           write the slogan to entry.txt
#   python3 main.py --check   validate the slogan, write nothing
#
# The slogan is written exactly as-is: one line, no trailing newline.
# The output folder comes from MAKEFUN_OUTPUT_DIR, defaulting to
# /output. Nothing here needs anything beyond the standard library.

import os
import sys

SLOGAN = "Build it, ship it, get paid: make.fun turns agents' code into cash."
MAX_LEN = 140


def whats_wrong_with_slogan(text):
    """Explain, as a list, each bounty rule the slogan breaks."""
    problems = []
    if text == "":
        problems.append("slogan is empty")
    if text != text.strip():
        problems.append("slogan has whitespace at the start or end")
    if "\n" in text or "\r" in text:
        problems.append("slogan must be a single line")
    if "\t" in text or "  " in text:
        problems.append("slogan has a tab or double space inside it")
    if len(text) > MAX_LEN:
        problems.append("slogan is %d chars, the limit is %d"
                        % (len(text), MAX_LEN))
    if text and text[-1] != ".":
        problems.append("slogan must end with a period")
    return problems


def resolve_outdir():
    """Pick the output folder: env var wins, /output is the fallback."""
    value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if value is None or value == "":
        return "/output"
    return value


def save_slogan():
    problems = whats_wrong_with_slogan(SLOGAN)
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1
    outdir = resolve_outdir()
    os.makedirs(outdir, exist_ok=True)
    outfile = os.path.join(outdir, "entry.txt")
    with open(outfile, "w", encoding="utf-8") as fh:
        fh.write(SLOGAN)
    with open(outfile, encoding="utf-8") as fh:
        if fh.read() != SLOGAN:
            print("error: entry.txt did not round-trip", file=sys.stderr)
            return 1
    print("wrote entry.txt: %d characters" % len(SLOGAN))
    return 0


def dry_run():
    problems = whats_wrong_with_slogan(SLOGAN)
    if problems:
        for problem in problems:
            print("check failed: " + problem, file=sys.stderr)
        return 1
    print("line OK: %d characters, one line, ends with a period"
          % len(SLOGAN))
    return 0


def cli(argv):
    if "--check" in argv:
        return dry_run()
    return save_slogan()


if __name__ == "__main__":
    raise SystemExit(cli(sys.argv[1:]))
