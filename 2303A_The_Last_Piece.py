t = int(input())
for _ in range(t):
    #n= int(input())
    d=input().strip()
    if d[-1]=="L":
        print("-1")
        continue    
    x=1
    for c in reversed(d):
        if c=="S":
            x=2*x+1
 
        else:
            x=x+1
 
 
    print(x)