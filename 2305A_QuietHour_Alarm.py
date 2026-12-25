import sys
 
def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    results = []
    
    for _ in range(t):
        a = int(input_data[idx])
        d = int(input_data[idx + 1])
        l = int(input_data[idx + 2])
        r = int(input_data[idx + 3])
        k = int(input_data[idx + 4])
        idx += 5
        
        curr = a
        for i in range(k):
            if l <= curr <= r:
                curr = r + 1
            if i < k - 1:
                curr += d
                
        results.append(str(curr))
        
    print('\n'.join(results))
 
if __name__ == '__main__':
    solve()