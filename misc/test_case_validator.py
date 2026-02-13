
import sys
import re

MAX_N = 2 * 10**5
MAX_N_STR = str(MAX_N)

DIGITS_RE = re.compile(r"^[0-9]+$")
TILE_RE = re.compile(r"^[0-9]{1,5}$")

def parse_n_bounded(n_line: str):
    """Parse n allowing leading zeros, but reject if value not in [1, MAX_N]
    without converting arbitrarily large integers."""
    if not DIGITS_RE.fullmatch(n_line):
        return None
    s = n_line.lstrip('0')
    if s == "":
        s = "0"
    # Compare as strings to avoid huge int conversion
    if len(s) > len(MAX_N_STR):
        return None
    if len(s) == len(MAX_N_STR) and s > MAX_N_STR:
        return None
    n = int(s)  # now small
    if not (1 <= n <= MAX_N):
        return None
    return n

def validate_case(n_line: str, tiles_line: str) -> bool:
    n = parse_n_bounded(n_line)
    if n is None:
        return False

    # Strict spacing: no leading/trailing spaces, tokens separated by single spaces
    if tiles_line == "":
        return False
    if tiles_line[0] == " " or tiles_line[-1] == " ":
        return False
    tokens = tiles_line.split(" ")
    if "" in tokens:  # multiple spaces
        return False
    if len(tokens) != n:
        return False

    for t in tokens:
        if not TILE_RE.fullmatch(t):
            return False
    return True

def main() -> None:
    data = sys.stdin.read()
    if data == "":
        print("False")
        return

    # Normalize newlines
    data = data.replace("\r\n", "\n").replace("\r", "\n")

    lines = data.split("\n")
    # Allow a single trailing newline; disallow any other empty lines
    if lines and lines[-1] == "":
        lines.pop()

    if not lines:
        print("False")
        return

    # Strict: no empty lines anywhere, and no leading/trailing whitespace on lines
    for ln in lines:
        if ln == "":
            print("False")
            return
        if ln != ln.strip():
            print("False")
            return

    # Each test case must be exactly 2 lines: n line and tiles line
    if len(lines) % 2 != 0:
        print("False")
        return

    for i in range(0, len(lines), 2):
        if not validate_case(lines[i], lines[i + 1]):
            print("False")
            return

    print("True")

if __name__ == "__main__":
    main()
