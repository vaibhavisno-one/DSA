t = int(input())
for _ in range(t):
    s = input().strip()
    n = len(s)
 
    has_plus2 = False
    has_minus2 = False
 
    for i in range(1, n - 1):
        if s[i] == s[i - 1] and s[i] == s[i + 1]:
            has_plus2 = True
        elif s[i - 1] != s[i] and s[i] != s[i + 1]:
            has_minus2 = True
 
    print(1 + (1 if has_plus2 else 0) + (1 if has_minus2 else 0))