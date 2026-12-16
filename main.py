import os
from math import gcd, isqrt

BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    for p in BASES:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    c = 1
    while True:
        y = r = q = g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        factor(r, out)
        factor(r, out)
        return
    d = pollard(n)
    factor(d, out)
    factor(n // d, out)


def factors(x):
    n = x
    out = []
    p = 2
    while p < 1000 and p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        rest = []
        factor(n, rest)
        out.extend(rest)
    out.sort()
    return " ".join(map(str, out))


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        nums = list(map(int, f.read().split()[1:]))
    cache = {}
    lines = []
    for x in nums:
        if x not in cache:
            cache[x] = factors(x)
        lines.append(cache[x])
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name.rsplit(".", 1)[0] + ".out", "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
