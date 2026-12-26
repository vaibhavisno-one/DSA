t = int(input())
 
for test in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
 
    # After using only the first element
    small = arr[0]
    big = arr[0]
 
    answer = arr[0]
 
    for i in range(1, n):
        x = arr[i]
 
 
        answer = max(answer, x - small, x, x + big)
 
 
        new_small = min(
            x,
            x + small,
            x + 2 * small
        )
 
        new_big = max(
            x,
            x + big,
            x + 2 * big
        )
 
        small = new_small
        big = new_big
 
    print(answer)