t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    
    prefix_mod = [0] * (n + 1)
    for i in range(n):
        prefix_mod[i + 1] = (prefix_mod[i] + a[i]) % k
    
    count = [0] * k
    ans = 0
    for r in range(1, n + 1):
        if r > k:
            count[prefix_mod[r - k - 1]] += 1
        ans += count[prefix_mod[r]]
    print(ans)