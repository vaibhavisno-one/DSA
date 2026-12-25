t = int(input())
 
for _ in range(t):
    n = int(input())
    p = list(map(int, input().split()))
 
    pos = [0] * (n + 1)
 
    for i, x in enumerate(p):
        pos[x] = i + 1
 
    ans = 0
    curr = 1
 
    for x in range(n, 0, -1):
        ans += abs(curr - pos[x])
        curr = pos[x]
 
    print(ans)