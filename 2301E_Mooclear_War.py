import sys, heapq
input = sys.stdin.readline
 
t = int(input())
 
for _ in range(t):
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
 
    g = [[] for i in range(n)]
    for i in range(m):
        u, v = map(int, input().split())
        g[u-1].append(v-1)
        g[v-1].append(u-1)
 
    mx = max(a)
    time = [-1] * n
    heap = []
    for i in range(n):
        if a[i] == mx:
            time[i] = 0
            heap.append((0, i))
 
    ans = 0
    while heap:
        d, u = heapq.heappop(heap)
        for v in g[u]:
            if time[v] == -1:
                time[v] = max(d + 1, mx - a[v])
                ans = max(ans, time[v])
                heapq.heappush(heap, (time[v], v))
 
    print(ans)