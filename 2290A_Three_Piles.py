t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
 
    total = a + b + c
    if total % 3 != 0:
        print("NO")
        continue
 
    k = total // 3
    cnt_lo = (a == k - 1) + (b == k - 1) + (c == k - 1)
    cnt_eq = (a == k)     + (b == k)     + (c == k)
    cnt_hi = (a == k + 1) + (b == k + 1) + (c == k + 1)
 
    print("YES" if cnt_lo == 1 and cnt_eq == 1 and cnt_hi == 1 else "NO")