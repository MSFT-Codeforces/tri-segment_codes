
def make_case(tiles):
    n = len(tiles)
    return f"{n}\n" + " ".join(tiles) + "\n"

cases = []

# 1) Minimum n, single tile '0' (repetition-only triple)
cases.append(make_case(["0"]))

# 2) Minimum n, single tile '9' (middle digit not divisible by 7 for length-3 codes)
cases.append(make_case(["9"]))

# 3) All equal, duplicates (all zeros, length=1)
cases.append(make_case(["0", "0", "0"]))

# 4) All equal, length=5 (forces total length 15, aligned segments)
cases.append(make_case(["00000", "00000", "00000", "00000"]))

# 5) Mixed lengths but all zeros (tests length-filtering + easy sums/mod7 when applicable)
cases.append(make_case(["0", "00", "000", "0000", "00000"]))

# 6) Boundary crossing likely for total length 6 (m=2), mixed lengths/digits
cases.append(make_case(["1", "23", "456", "7890"]))

# 7) Boundary crossing likely for total length 9 (m=3), includes leading zeros tile
cases.append(make_case(["12", "345", "67890", "007", "89"]))

# 8) Boundary crossing likely for total length 12 (m=4)
cases.append(make_case(["11111", "22222", "33", "4444"]))

# 9) Leading zeros in middle-segment candidates
cases.append(make_case(["0007", "07", "0", "7000", "1"]))

# 10) Many duplicates (tests frequency counting vs dedup)
cases.append(make_case(["12", "12", "12", "34", "34", "5", "5", "5"]))

# 11) Repetition allowed + ordered triples (only '000' and '777' can satisfy equal sums for m=1)
cases.append(make_case(["0", "7"]))

# 12) Skewed distribution: many length-1, few length-5
cases.append(make_case(["0", "1", "2", "3", "4", "5", "6", "8", "00000", "99999"]))

# 13) Likely no valid triples: length=1 only, middle digit never 0 or 7
cases.append(make_case(["1", "2", "3"]))

# 14) Mixed lengths/digits, includes 7, multiples of 7-looking tiles, leading zeros, etc.
cases.append(make_case(["0", "7", "14", "28", "000", "12345", "999", "0101", "700", "42", "6", "33333"]))

# 15) Digit extremes across all lengths (all 9s)
cases.append(make_case(["9", "99", "999", "9999", "99999"]))

print("**Test Cases: **")
for i, tc in enumerate(cases, 1):
    print(f"Input {i}:")
    print(tc, end="")
    if i != len(cases):
        print()
