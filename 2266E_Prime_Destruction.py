t = int(input())
MAX = 200000
 
is_prime = bytearray(b'\x01') * (MAX + 1)
is_prime[0] = is_prime[1] = 0
import math
for i in range(2, int(math.isqrt(MAX)) + 1):
    if is_prime[i]:
        step = i
        start = i * i
        is_prime[start:MAX+1:step] = b'\x00' * (((MAX - start)//step) + 1)
primes = [i for i in range(2, MAX+1) if is_prime[i]]
 
divs = [[] for _ in range(MAX+1)]
for p in primes:
    for m in range(p, MAX+1, p):
        divs[m].append(p)
 
for _ in range(t):
    n_k = input().split()
    while len(n_k) < 2:
        n_k += input().split()
    n, k = map(int, n_k)
    a = []
    while len(a) < n:
        a += list(map(int, input().split()))
    mx = max(a) if a else 0
    if mx <= k:
        print(0)
        continue
    dp = [0] * (mx + 1)
    for x in range(k+1, mx+1):
        best = None
        for p in divs[x]:
            cand = p * dp[x//p]
            if best is None or cand < best:
                best = cand
                if best == 0:
                    break
        dp[x] = 1 + best
    ans = 0
    for v in a:
        if v > k:
            ans += dp[v]
    print(ans)