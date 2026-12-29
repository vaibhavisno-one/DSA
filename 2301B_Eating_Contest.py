t=int(input())
 
for _ in range(t):
    n,m=map(int,input().split())
    x,y=map(int,input().split())
 
    if (x==1 or y==1 or n==x or m==y or (n*m)%2 ==0):
        print("alice")
 
 
    else:
        print("bob")