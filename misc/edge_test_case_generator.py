
import sys, random

def emit_case_header(i: int):
    sys.stdout.write(f"Input {i}:\n")

def emit_case(tiles):
    n = len(tiles)
    sys.stdout.write(f"{n}\n")
    sys.stdout.write(" ".join(tiles) + "\n\n")

def emit_case_repeat(n, tile):
    sys.stdout.write(f"{n}\n")
    if n == 1:
        sys.stdout.write(tile + "\n\n")
    else:
        # Fast for repeated identical tile; avoids building a list of size n
        sys.stdout.write((tile + " ") * (n - 1) + tile + "\n\n")

def emit_case_stream(n, tile_generator):
    """Emit n tiles generated on the fly, space-separated on one line."""
    sys.stdout.write(f"{n}\n")
    first = True
    for _ in range(n):
        t = tile_generator()
        if first:
            sys.stdout.write(t)
            first = False
        else:
            sys.stdout.write(" " + t)
    sys.stdout.write("\n\n")

sys.stdout.write("Test Cases:\n")

# 1) Minimum n, trivially valid (repetition allowed)
emit_case_header(1)
emit_case(["0"])

# 2) Minimum n, trivially invalid
emit_case_header(2)
emit_case(["1"])

# 3) Small, length=3 only; only digits 0 or 7 can work as middle digit
emit_case_header(3)
emit_case(["0", "7"])

# 4) Many duplicates (all identical), tests multiplicity and ordered triples
emit_case_header(4)
emit_case(["0"] * 5)

# 5) All length-5 tiles: aligned (m=5), sums filtering + leading zeros
emit_case_header(5)
emit_case(["00000", "00007", "00014", "12345", "70000", "99999"])

# 6) All length-2 tiles: aligned for total length 6 (m=2), middle mod 7 on 2 digits
emit_case_header(6)
emit_case(["34", "07", "70", "16"])

# 7) Boundary crossing (total=6, lengths 1+1+4), order-sensitive; leading zero in middle segment
emit_case_header(7)
emit_case(["3", "4", "0734"])

# 8) Boundary crossing both boundaries (total=6, lengths 1+2+3)
emit_case_header(8)
emit_case(["3", "40", "734"])

# 9) Total length 9 (m=3), boundary crossing; includes duplicates
emit_case_header(9)
emit_case(["22", "11", "40113", "40113"])

# 10) Total length 12 (m=4), strong boundary crossing: 5+5+2, middle is 4 digits
emit_case_header(10)
emit_case(["20001", "00111", "00"])

# 11) Total length 15 (m=5), all sums equal (7), only some middles divisible by 7
emit_case_header(11)
emit_case(["70000", "00007", "61000", "00106", "52000", "43000", "34000", "25000"])

# 12) No valid triples (length 3 always, but middle digit never divisible by 7)
emit_case_header(12)
emit_case(["1", "2"])

# 13) Max n stress: all "0" length 1 => every triple valid, answer ~ n^3 (mod)
emit_case_header(13)
emit_case_repeat(200000, "0")

# 14) Max n stress: mixed lengths/digits (many invalid |S|%3), varied leading zeros
emit_case_header(14)
random.seed(12345)
digits = "0123456789"
def gen_tile():
    L = random.randint(1, 5)
    return "".join(random.choice(digits) for _ in range(L))
emit_case_stream(200000, gen_tile)

# 15) Skewed distribution: all length-5 with equal digit sum, but only 1 tile divisible by 7
emit_case_header(15)
tiles15 = ["70000"] + ["61000"] * 49
emit_case(tiles15)
