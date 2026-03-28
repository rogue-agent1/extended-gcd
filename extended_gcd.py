#!/usr/bin/env python3
"""Extended Euclidean algorithm + CRT."""
import sys
def egcd(a,b):
    if a==0: return b,0,1
    g,x,y=egcd(b%a,a)
    return g,y-(b//a)*x,x
def mod_inv(a,m):
    g,x,_=egcd(a%m,m)
    if g!=1: return None
    return x%m
def crt(remainders,moduli):
    M=1
    for m in moduli: M*=m
    x=0
    for r,m in zip(remainders,moduli):
        Mi=M//m; yi=mod_inv(Mi,m); x+=r*Mi*yi
    return x%M
def main():
    if "--demo" in sys.argv:
        print("Extended GCD:")
        for a,b in [(35,15),(252,198),(17,13)]:
            g,x,y=egcd(a,b)
            print(f"  gcd({a},{b})={g}, {a}*{x}+{b}*{y}={a*x+b*y}")
        print("\nModular inverse:")
        for a,m in [(3,7),(10,17)]:
            inv=mod_inv(a,m)
            print(f"  {a}^-1 mod {m} = {inv} (verify: {a*inv%m})")
        print("\nChinese Remainder Theorem:")
        r,m=[2,3,2],[3,5,7]
        x=crt(r,m)
        print(f"  x≡{r} mod {m} → x={x}")
    elif len(sys.argv)>2:
        a,b=int(sys.argv[1]),int(sys.argv[2])
        g,x,y=egcd(a,b);print(f"gcd={g}, x={x}, y={y}")
if __name__=="__main__": main()
