#!/usr/bin/env python3
"""Extended GCD, modular inverse, CRT — zero dependencies."""

def extended_gcd(a, b):
    if a == 0: return b, 0, 1
    g, x, y = extended_gcd(b % a, a)
    return g, y - (b // a) * x, x

def mod_inverse(a, m):
    g, x, _ = extended_gcd(a % m, m)
    if g != 1: raise ValueError(f"No inverse: gcd({a},{m})={g}")
    return x % m

def crt(remainders, moduli):
    """Chinese Remainder Theorem."""
    M = 1
    for m in moduli: M *= m
    x = 0
    for r, m in zip(remainders, moduli):
        Mi = M // m
        yi = mod_inverse(Mi, m)
        x += r * Mi * yi
    return x % M

def test():
    g, x, y = extended_gcd(35, 15)
    assert g == 5 and 35*x + 15*y == 5
    assert mod_inverse(3, 7) == 5  # 3*5=15≡1(mod 7)
    assert mod_inverse(7, 11) == 8  # 7*8=56≡1(mod 11)
    # CRT: x≡2(mod 3), x≡3(mod 5), x≡2(mod 7) → x=23
    assert crt([2,3,2], [3,5,7]) == 23
    print("All tests passed!")

if __name__ == "__main__": test()
