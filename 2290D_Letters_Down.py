import sys
 
def solve():
    data = sys.stdin.buffer.read().split()
    idx = 0
    t = int(data[idx]); idx += 1
    res = []
    for _ in range(t):
        n = int(data[idx]); idx += 1
        s = data[idx]; idx += 1
 
        # nxt[c] = largest letter <= c not yet used in an operation (DSU "prev")
        parent = list(range(26))
        def find(x):
            if x < 0:
                return -1
            if parent[x] == x:
                return x
            parent[x] = find(parent[x])
            return parent[x]
 
        ans = 0
        for j in range(n // 2):
            u = s[j] - 97
            v = s[n - 1 - j] - 97
            while u != v:
                if u > v:
                    hi, lo = u, v
                else:
                    hi, lo = v, u
                # we must operate on letter hi (or something collapsing into it)
                r = find(hi)
                if r < lo + 1 or r < 1:
                    break
                ans += 1
                parent[r] = r - 1     # letter r consumed: now becomes r-1
                u = find(u)
                v = find(v)
        res.append(str(ans))
    sys.stdout.write("\n".join(res) + "\n")
 
solve()