t = int(input())
 
for test in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
 
    answer = 0
 
    for i in range(n):
        if i % 2 == 0:
            answer = answer + arr[i]
        else:
            answer = answer - arr[i]
 
    print(answer)