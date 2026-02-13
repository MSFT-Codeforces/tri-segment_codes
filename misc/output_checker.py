
import os
import re
from typing import Tuple, List, Optional

MOD = 998244353


def _normalize_newlines(s: str) -> str:
    # Convert Windows/Mac newlines to '\n' for consistent checking.
    return s.replace("\r\n", "\n").replace("\r", "\n")


def _parse_input(input_text: str) -> Tuple[bool, str, Optional[int], Optional[List[str]]]:
    """
    Single test case per statement.

    Returns: (ok, reason, n, tiles)
    """
    s = _normalize_newlines(input_text)
    toks = s.split()
    if not toks:
        return False, "Invalid input: empty input", None, None

    try:
        n = int(toks[0])
    except Exception:
        return False, f"Invalid input: first token is not an integer: {toks[0]!r}", None, None

    if not (1 <= n <= 2 * 10**5):
        return False, f"Invalid input: n={n} out of range [1..200000]", None, None

    if len(toks) != 1 + n:
        got = len(toks) - 1
        return False, f"Invalid input: expected {n} tile strings, got {got}", None, None

    tiles = toks[1:]
    for idx, t in enumerate(tiles, start=1):
        L = len(t)
        if not (1 <= L <= 5):
            return False, f"Invalid input: tile {idx} length {L} out of range [1..5]", None, None
        if not t.isdigit():
            return False, f"Invalid input: tile {idx} contains non-digit characters: {t!r}", None, None

    return True, "OK", n, tiles


_INT_RE = re.compile(r"-?\d+\Z")


def _check_strict_single_int(output_text: str) -> Tuple[bool, str, Optional[int]]:
    """
    Enforce strict output format:
      - exactly one integer on the only line
      - optionally one trailing newline at EOF
      - no extra whitespace/tokens/lines
    """
    s = _normalize_newlines(output_text)

    if s == "":
        return False, "Output format error: empty output (expected one integer)", None

    # Allow exactly one trailing newline.
    if s.endswith("\n"):
        s = s[:-1]
        if s.endswith("\n"):
            return False, "Output format error: more than one trailing newline (extra blank line)", None

    # After removing the single allowed trailing newline, there must be no other newlines.
    if "\n" in s:
        return False, "Output format error: multiple lines found (expected exactly one line with one integer)", None

    if s == "":
        return False, "Output format error: output contains only a newline (expected one integer)", None

    # Disallow any other whitespace (spaces, tabs, etc.)
    for ch in s:
        if ch.isspace():
            name = "space" if ch == " " else repr(ch)
            return False, f"Output format error: unexpected whitespace character {name} in output", None

    if _INT_RE.fullmatch(s) is None:
        return False, f"Output format error: expected an integer, got {s!r}", None

    try:
        val = int(s)
    except Exception:
        return False, f"Output format error: cannot parse integer {s!r}", None

    return True, "OK", val


def check(input_text: str, output_text: str) -> Tuple[bool, str]:
    # Parse/validate input (for consistency with statement; not solving the problem).
    ok_in, reason_in, n, tiles = _parse_input(input_text)
    if not ok_in:
        return False, reason_in

    # Output: one integer
    ok_out, reason_out, ans = _check_strict_single_int(output_text)
    if not ok_out:
        return False, reason_out
    assert ans is not None

    # "Output modulo 998244353" => canonical representative in [0, MOD-1].
    if not (0 <= ans < MOD):
        return False, f"Output value error: {ans} is out of allowed range [0..{MOD-1}] (answer must be modulo {MOD})"

    # Correctness cannot be validated without solving.
    return True, "OK"


if __name__ == "__main__":
    in_path = os.environ.get("INPUT_PATH")
    out_path = os.environ.get("OUTPUT_PATH")
    if not in_path or not out_path:
        raise SystemExit("Environment variables INPUT_PATH and OUTPUT_PATH must be set")

    with open(in_path, "r", encoding="utf-8") as f:
        input_text = f.read()
    with open(out_path, "r", encoding="utf-8") as f:
        output_text = f.read()

    ok, _ = check(input_text, output_text)
    print("True" if ok else "False")
