"""Recompute the numeric examples used in the six guides."""
import math
from fractions import Fraction

checks = []


def eq(name, got, want):
    checks.append((name, got, want, got == want))


def close(name, got, want, tol=1e-9):
    checks.append((name, got, want, abs(got - want) <= tol))


eq("100101_2", int("100101", 2), 37)
eq("7254_8", int("7254", 8), 3756)
eq("3F9_16", int("3F9", 16), 1017)
eq("1011.101_2", Fraction(int("1011101", 2), 8), Fraction(93, 8))
eq("7254.341_8", Fraction(int("7254341", 8), 8 ** 3), Fraction(3756, 1) + Fraction(225, 512))
eq("3F9.0C_16", Fraction(int("3F90C", 16), 16 ** 2), Fraction(1017, 1) + Fraction(3, 64))
eq("101101011_2", int("101101011", 2), 363)
eq("553_8", int("553", 8), 363)
eq("16B_16", int("16B", 16), 363)
eq("0.625*2", 0.625 * 2, 1.25)
eq("23 dec in 8 bits", format(23, "08b"), "00010111")
eq("-26 invert", format((~0b00011010) & 0xFF, "08b"), "11100101")
eq("-26 +1", format(((~0b00011010) & 0xFF) + 1, "08b"), "11100110")
eq("additive -5 4bit", format(-5 + 8, "04b"), "0011")
eq("additive -5 8bit", format(-5 + 128, "08b"), "01111011")
eq("additive -128 8bit", format(-128 + 128, "08b"), "00000000")
eq("additive +127 8bit", format(127 + 128, "08b"), "11111111")

eq("12345678+0.87654321 truncated", int(12345678 + 0.87654321), 12345678)
close("1234.567+0.004321", 1234.567 + 0.004321, 1234.571321)
eq("stored 0.1234571E4", Fraction(1234571, 10000) * 10 ** 4, Fraction(1234571, 1))
close("multiplication", 0.3141592 * 0.2718281, 0.08539729843352, 1e-15)
eq("normalized product", 0.08539729843352 * 10, 0.8539729843352)

eq("2^50", 2 ** 50, 1125899906842624)
close("2^50 years at 1 op/s", 2 ** 50 / (3600 * 24 * 365.25), 35.7e6, 2e5)
eq("5*4/2", 5 * 4 // 2, 10)
eq("n(n-1)/2 n=1e6", 10 ** 6 * (10 ** 6 - 1) // 2, 499999500000)
close("1e12 us in days", 1e12 / 1e6 / 86400, 11.574, 0.01)
close("n log2 n at 1e6 us", 1e6 * math.log2(1e6) / 1e6, 19.9316, 0.01)
close("10x n^2", 10 ** 2, 100)
close("10x n^3", 10 ** 3, 1000)

eq("2b A[3] 1000+3*4", 1000 + 3 * 4, 1012)
eq("2b A[5] 2000+5*8", 2000 + 5 * 8, 2040)
eq("2b row-major 3x4 A[1][2]", 1000 + (1 * 4 + 2) * 4, 1024)
eq("2b col-major 3x4 A[1][2]", 1000 + (2 * 3 + 1) * 4, 1028)
eq("2b A[2][1] 4x3 row-major", 500 + (2 * 3 + 1) * 4, 528)
eq("2b capacity 8", 4 * 2, 8)
P = (1 << 15) - 1
M = sum(1 << i for i in (0, 1, 8, 11, 12))
inter = M & sum(1 << i for i in (1, 2, 11))
bits = lambda v: " ".join("".join("1" if v & (1 << (g * 5 + b)) else "0" for b in range(5)) for g in range(3))
eq("2a bitset P", P, (1 << 15) - 1)
eq("2a bitset M", M, 6403)
eq("2a bitset M string", bits(M), "11000 00010 01100")
eq("2a bitset intersection", inter, 2050)
eq("2a bitset intersection string", bits(inter), "01000 00000 01000")
eq("1a division stored", f"{0.276073593605935:.7f}", "0.2760736")

eq("3b h for 1023", int(math.log2(1023 + 1) - 1), 9)
eq("3b h for 1e6", int(math.floor(math.log2(10 ** 6))), 19)
eq("3b n for h=3", 2 ** (3 + 1) - 1, 15)
eq("3b leaves h=3", 2 ** 3, 8)
eq("3b parent of 6", (6 - 1) // 2, 2)

bad = [c for c in checks if not c[3]]
for name, got, want, ok in checks:
    print(("ok  " if ok else "FAIL"), name, "=", got, "| expected", want)
print()
print(f"{len(checks) - len(bad)}/{len(checks)} passed")
raise SystemExit(1 if bad else 0)
