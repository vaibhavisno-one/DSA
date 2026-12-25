t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
 
    color = 'R'   # pen starts writing in red
    switches = 0
 
    for ch in s:
        if ch != color:
            switches += 1
            color = ch          # manual switch to needed color
        # write letter, then pen auto-flips
        color = 'B' if color == 'R' else 'R'
 
    print(switches)