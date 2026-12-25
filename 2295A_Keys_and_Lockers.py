t = int(input())
 
for _ in range(t):
    n = int(input())
    l = list(map(int, input().split()))
 
    low = 99999999
 
    for i in l:
        if i % 3 != 2:
            low = min(low, i)
 
    if low == 99999999:
        print(-1)
    else:
        print(low)