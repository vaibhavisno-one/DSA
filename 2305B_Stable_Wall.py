import sys
 
def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    results = []
    
    for _ in range(t):
        n = int(input_data[idx])
        m = int(input_data[idx + 1])
        idx += 2
        
        layers = input_data[idx : idx + n]
        idx += n
        
        # Sort layers from most bricks (bottom) to fewest bricks (top)
        layers.sort(key=lambda s: s.count('#'), reverse=True)
        
        possible = True
        for i in range(n - 1):
            bottom = layers[i]
            top = layers[i + 1]
            for j in range(m):
                if top[j] == '#' and bottom[j] == '.':
                    possible = False
                    break
            if not possible:
                break
                
        results.append("YES" if possible else "NO")
        
    print('\n'.join(results))
 
if __name__ == '__main__':
    solve()