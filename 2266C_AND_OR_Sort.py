t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    if s[0] == '1':
        print(s.count('0'))
    else:
        total0 = s.count('0')
        pref1 = 0
        ans = n
        for p in range(1, n + 1):
            if s[p - 1] == '1':
                pref1 += 1
            cost = pref1 + total0 - (p - pref1)
            if cost < ans:
                ans = cost
        print(ans)