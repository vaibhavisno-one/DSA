t=int(input())
 
for _ in range(t):
    n=int(input())
    val=list(map(int,input().split()))
    store=set()
    count=0
    
    
 
    for i in  range(len(val)):
        for j in range(i,len(val)):
            store.add(val[i]+val[j])
            
            
 
    for num in val:
        if num in store:
            count+=1
 
 
    print(count)