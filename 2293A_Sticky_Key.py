t= int(input())
 
for _ in range(t):
    n=int(input())
    s=input()
 
    valid= set()
    
    for i in range(n):
        if s[i]==s[i+1]:
            pas=s[:i]+ s[i+1:]
 
            valid.add(pas)
 
 
 
    print(len(valid))