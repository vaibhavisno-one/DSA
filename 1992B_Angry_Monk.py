t=int(input())
 
for _ in range(t):
    n,k=map(int,input().split())
    arr=list(map(int,input().split()))
 
    arr.sort()
    cost=0
    m=arr[-1]
    deduct=(m-1)+m
    
    for num in arr:
        cost=cost+(num-1)+num
 
    
    print(cost-deduct)