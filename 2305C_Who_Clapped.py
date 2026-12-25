t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    
    possible = True
    for i in range(n - 1):
        if abs(a[i + 1] - a[i]) > 1:
            possible = False
            break
            
    if not possible:
        print(-1)
    else:
        claps = 0
        for i in range(n):
            from_left = (i > 0 and a[i] == a[i - 1] + 1)
            from_right = (i < n - 1 and a[i] == a[i + 1] + 1)
            if not from_left and not from_right:
                claps += 1
        print(claps)