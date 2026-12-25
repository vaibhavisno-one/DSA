t = int(input())
 
for test_case in range(t):
    n = int(input())
 
    if n == 2:
        answer = [3, 3, 3]
 
    else:
        even_lasers = []
 
        for laser in range(2 * n - 2, 3, -2):
            even_lasers.append(laser)
 
        if n % 3 == 2:
            odd_lasers = []
 
            for laser in range(2 * n - 1, 2, -2):
                odd_lasers.append(laser)
 
            answer = even_lasers + odd_lasers + even_lasers
        else:
            answer = even_lasers + even_lasers + even_lasers
 
    print(len(answer))
    print(*answer)