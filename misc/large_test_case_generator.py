
import sys, random

def emit_case(case_no: int, n: int, token_iter):
    out = sys.stdout
    out.write(f"Input {case_no}:\n")
    out.write(str(n) + "\n")

    first = True
    buf = []
    CHUNK = 5000

    for tok in token_iter:
        buf.append(tok)
        if len(buf) >= CHUNK:
            if first:
                out.write(" ".join(buf))
                first = False
            else:
                out.write(" " + " ".join(buf))
            buf.clear()

    if buf:
        if first:
            out.write(" ".join(buf))
        else:
            out.write(" " + " ".join(buf))

    out.write("\n\n")


def repeat_token(token: str, n: int):
    for _ in range(n):
        yield token


def cycle_tokens(tokens, n: int):
    m = len(tokens)
    for i in range(n):
        yield tokens[i % m]


def blocks(pairs, n_expected: int):
    # pairs: list of (token, count)
    total = 0
    for tok, cnt in pairs:
        for _ in range(cnt):
            yield tok
        total += cnt
    assert total == n_expected


def rand_str(L: int) -> str:
    # length-L digit string with leading zeros
    return f"{random.randrange(10**L):0{L}d}"


def random_len5(n: int):
    for _ in range(n):
        yield rand_str(5)


def random_mixed_lengths(n: int):
    # guaranteed spread across lengths 1..5 (cyclic), digits random
    for i in range(n):
        L = (i % 5) + 1
        yield rand_str(L)


def main():
    sys.stdout.write("**Test Cases: **\n")

    N = 200000

    # 1) Max-validity aligned: all length-1 zeros (every triple valid)
    emit_case(1, N, repeat_token("0", N))

    # 2) Max-validity aligned: all length-5 zeros (every triple valid)
    emit_case(2, N, repeat_token("00000", N))

    # 3) Guaranteed zero answer: all length-1 '1' (middle digit never divisible by 7)
    emit_case(3, N, repeat_token("1", N))

    # 4) Boundary-crossing stress but easy validity: mixed lengths, all zeros
    # Any triple with |S| divisible by 3 is mission-stable; stresses boundary logic + length filtering.
    emit_case(4, N, cycle_tokens(["0", "00", "000", "0000", "00000"], N))

    # 5) Leading zeros in middle segment + boundary crossing (constructs valid patterns)
    # Stable example: "07000" + "70007" + "00" => segments "0700","0700","0700"; middle "0700" divisible by 7.
    emit_case(5, N, blocks([("07000", 90000), ("70007", 90000), ("00", 20000)], N))

    # 6) Skewed distribution: mostly length-5 random, few short lengths
    random.seed(6)
    def case6_gen():
        for _ in range(195000):
            yield rand_str(5)
        for _ in range(4000):
            yield rand_str(1)
        for _ in range(1000):
            yield rand_str(3)
    emit_case(6, N, case6_gen())

    # 7) Max diversity: large n, varied lengths 1..5 with random digits
    random.seed(7)
    emit_case(7, N, random_mixed_lengths(N))

    # 8) Heavy duplicates, equal digit sums but mod-7 depends on middle (length-5)
    # "00007" sum=7 and divisible by 7; "00016" sum=7 but not divisible by 7.
    # Condition1 always holds; Condition2 forces middle tile type.
    emit_case(8, N, blocks([("00007", 100000), ("00016", 100000)], N))

    # 9) Order-sensitivity (middle-position matters), aligned segments with length-2 tiles
    # Both have digit sum 7, but only "70" is divisible by 7.
    emit_case(9, N, blocks([("70", 120000), ("16", 80000)], N))

    # 10) Length-filtering stress: only lengths 1 and 2, all zeros
    # Many triples have total length 4 or 5 (invalid), only totals 3 or 6 are valid.
    emit_case(10, N, blocks([("0", 100000), ("00", 100000)], N))


if __name__ == "__main__":
    main()
