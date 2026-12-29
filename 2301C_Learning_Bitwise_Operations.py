import sys
input = sys.stdin.readline
 
def solve(arr, b, k):
    if b < 0:
        return 0
    if len(arr) == k:
        or_val = 0
        and_val = arr[0]
        for x in arr:
            or_val |= x
            and_val &= x
        # keep only bits 0..b; higher bits are already counted
        return (or_val - and_val) & ((2 << b) - 1)
 
    zeros = []
    ones = []
    for x in arr:
        if (x >> b) & 1:
            ones.append(x)
        else:
            zeros.append(x)
 
    if len(zeros) >= k and len(ones) >= k:
        return min(solve(zeros, b - 1, k), solve(ones, b - 1, k))
    elif len(zeros) >= k:
        return solve(zeros, b - 1, k)
    elif len(ones) >= k:
        return solve(ones, b - 1, k)
    else:
        return (1 << b) + solve(arr, b - 1, k)
 
t = int(input())
 
for _ in range(t):
    n, k = map(int, input().split())
    val = list(map(int, input().split()))
    print(solve(val, 19, k))