t = int(input())
 
for _ in range(t):
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
 
    a.sort(reverse=True)
    b.sort(reverse=True)
 
    # prefix sums
    pa = [0]
    for x in a:
        pa.append(pa[-1] + x)
 
    pb = [0]
    for x in b:
        pb.append(pb[-1] + x)
 
    best = -10**30
    for k in range(1, min(n, m) + 1):
        best = max(best, 2 * (pa[k] + pb[k]) - min(a[k-1], b[k-1]))
        if k < n:
            best = max(best, 2 * (pa[k+1] + pb[k]) - a[k])
        if k < m:
            best = max(best, 2 * (pa[k] + pb[k+1]) - b[k])
 
    print(best)