from __future__ import annotations

import math
import sys

from calc_data import EXAMPLES, KEYS, PRACTICE, THEORY_TOC

GOLDEN = {
    "3F9₁₆ → desítkově": "MENU 3 xbox 3 tan 9 eq x2",
    "14₁₀ → binárně": "MENU 3 1 4 eq log",
    "7254₈ → desítkově": "MENU 3 ln 7 2 5 4 eq x2",
    "101101011₂ → oktal / hex": "MENU 3 log 1 0 1 1 0 1 0 1 1 eq ln xbox",
    "1101₂ + 1011₂": "MENU 3 log 1 1 0 1 add 1 0 1 1 eq",
    "101101₂ + 111011₂": "MENU 3 log 1 0 1 1 0 1 add 1 1 1 0 1 1 eq",
    "−19 v 8 bitech": "MENU 3 x2 minus 1 9 eq xbox OPTN 3 tan tan eq",
    "2^50": "MENU 1 2 xbox 5 0 eq",
    "3^40": "MENU 1 3 xbox 4 0 eq",
    "50!": "MENU 1 5 0 SHIFT inv eq",
    "2^40": "MENU 1 2 xbox 4 0 eq",
    "n^2 pro n = 10^6, 1 µs/op": "MENU 1 1 e10 6 x2 div 8 dot 6 4 e10 1 0 eq",
    "n log2 n pro n = 10^6": "MENU 1 1 e10 6 mul log 2 SHIFT rparen 1 e10 6 rparen div 1 e10 6 eq",
    "A[3], báze 1000, s = 4": "MENU 1 1 0 0 0 add 3 mul 4 eq",
    "A[1][2], po řádcích, m = 4, s = 4": "MENU 1 1 0 0 0 add lparen 1 mul 4 add 2 rparen mul 4 eq",
    "M = {0,1,8,11,12}, N = {1,2,11}": "MENU 3 x2 6 4 0 3 OPTN 3 2 0 5 4 eq log",
    "n = 15 uzlů": "MENU 1 log 2 SHIFT rparen 1 6 rparen sub 1 eq 2 xbox 3 eq",
    "2^31 uzlů": "MENU 1 2 xbox 3 1 eq",
    "0,8125₁₀ → 0,1101₂": "MENU 1 0 dot 8 1 2 5 mul 1 6 eq MENU 3 1 3 eq log",
}


def main() -> None:
    assert int("1110", 2) == 14
    assert int("3F9", 16) == 1017
    assert int("7254", 8) == 3756
    assert int("101101011", 2) == int("553", 8) == int("16B", 16) == 363
    assert 0b1101 + 0b1011 == 0b11000 == 24
    assert 0b101101 + 0b111011 == 0b1101000 == 104
    assert (-19) & 0xFFFFFFFF == 0xFFFFFFED
    assert 2**50 == 1_125_899_906_842_624
    assert 3**40 == 12_157_665_459_056_928_801
    assert str(math.factorial(50)).startswith("304140932")
    assert abs(10**12 / 86400 / 10**6 - 11.574074074) < 1e-9
    assert abs(10**6 * math.log2(10**6) / 10**6 - 19.931568569) < 1e-9
    assert 1000 + 3 * 4 == 1012
    assert 1000 + (1 * 4 + 2) * 4 == 1024
    assert 6403 & 2054 == 2050 == 0x0802
    assert 2**4 - 1 == 15 and 2**3 == 8
    assert 2**31 == 2_147_483_648
    assert int("2F7", 16) == 759
    assert 0b11101 + 0b10111 == 0b110100 == 52
    assert 2**40 == 1_099_511_627_776
    assert math.factorial(25) == 15_511_210_043_330_985_984_000_000
    assert abs(10**14 / 86400 / 10**6 - 1157.407407407) < 1e-9
    assert 2000 + 5 * 8 == 2040
    assert 2000 + (2 * 5 + 3) * 8 == 2104
    assert (1 + 4 + 128 + 1024 + 16384) & (4 + 128 + 512) == 132 == 0x0084
    assert 2**5 - 1 == 31 and 2**4 == 16

    assert len(EXAMPLES) == 9, len(EXAMPLES)
    assert sum(len(e.cases) for e in EXAMPLES) == 19
    assert len(THEORY_TOC) == 6, len(THEORY_TOC)
    assert sum(len(sections) for _, _, sections in THEORY_TOC) == 32
    assert [code for code, _, _ in THEORY_TOC] == ["1a", "1b", "2a", "2b", "3a", "3b"]
    all_titles = [title for _, _, sections in THEORY_TOC for title in sections]
    assert len(all_titles) == len(set(all_titles))
    codes = [e.code for e in EXAMPLES]
    assert codes == [str(i) for i in range(1, 10)], codes
    for ex in EXAMPLES:
        assert 1 <= len(ex.cases) <= 4, (ex.code, len(ex.cases))
        assert 2 <= len(ex.traps) <= 3, ex.code
        for case in ex.cases:
            assert 2 <= len(case.steps) <= 8, (ex.code, case.label)
            for step in case.steps:
                assert 1 <= len(step.keys) <= 16, (ex.code, step.keys)
                for key in step.keys:
                    assert key in KEYS, (ex.code, key)
                assert len(step.screen) <= 44, (ex.code, step.screen)
                assert len(step.why) <= 95, (ex.code, step.why)
            assert case.result
            assert case.exact
            # The final screen may still show the expression (3^40); the
            # result string is asserted in expected_displays below.
            assert case.label in GOLDEN, case.label
            got = " ".join(key for step in case.steps for key in step.keys)
            assert got == GOLDEN[case.label], (case.label, got)
    assert set(GOLDEN) == {c.label for e in EXAMPLES for c in e.cases}
    expected_displays = {
        "3F9₁₆ → desítkově": "1017",
        "14₁₀ → binárně": "0000 0000 0000 0000\n0000 0000 0000 1110",
        "7254₈ → desítkově": "3756",
        "101101011₂ → oktal / hex": "0000016B",
        "1101₂ + 1011₂": "0000 0000 0000 0000\n0000 0000 0001 1000",
        "101101₂ + 111011₂": "0000 0000 0000 0000\n0000 0000 0110 1000",
        "−19 v 8 bitech": "000000ED",
        "M = {0,1,8,11,12}, N = {1,2,11}": "0000 0000 0000 0000\n0000 1000 0000 0010",
        "n = 15 uzlů": "8",
        "2^31 uzlů": "2147483648",
        "0,8125₁₀ → 0,1101₂": "0000 0000 0000 0000\n0000 0000 0000 1101",
    }
    for label, display in expected_displays.items():
        case = next(c for e in EXAMPLES for c in e.cases if c.label == label)
        assert case.result == display, (label, case.result)
    for label in ("2^50", "3^40", "50!", "2^40", "n^2 pro n = 10^6, 1 µs/op",
                  "n log2 n pro n = 10^6", "2^31 uzlů"):
        case = next(c for e in EXAMPLES for c in e.cases if c.label == label)
        assert case.result != case.exact, label
    for ex in EXAMPLES:
        if ex.mode == "Base-N":
            assert ex.code in {"1", "2", "3", "7", "9"}, ex.code
            for case in ex.cases:
                if case.value is not None:
                    assert -2_147_483_648 <= case.value <= 2_147_483_647, (case.label, case.value)
        else:
            assert ex.mode == "Calculate", ex.mode
    assert set(PRACTICE) <= {e.code for e in EXAMPLES}, set(PRACTICE)
    for code, p in PRACTICE.items():
        assert len(p.parts) == len(p.answers) == len(p.steps) and 1 <= len(p.parts) <= 2, code
    print(f"OK calc data: {len(EXAMPLES)} examples, {sum(len(e.cases) for e in EXAMPLES)} cases, {len(PRACTICE)} practice sets")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(f"FAIL calc data: {exc}", file=sys.stderr)
        raise
