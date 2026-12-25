t = int(input())
 
for test in range(t):
    n = int(input())
    cost = 1
 
    while True:
        possible_oranges = 0
 
        for i in range(1, cost + 1):
            possible_oranges += i * (cost // i)
 
        if possible_oranges >= n:
            break
 
        cost += 1
    count = [0] * (cost + 1)
 
    left = n
 
    for oranges in range(cost, 0, -1):
        maximum_groups = cost // oranges
 
        groups = min(maximum_groups, left // oranges)
 
        count[oranges] = groups
        left = left - groups * oranges
 
    answer = []
    bag_number = 1
 
 
    for oranges in range(1, cost + 1):
        for group in range(count[oranges]):
 
            for j in range(oranges):
                answer.append(bag_number)
 
            bag_number += 1
 
    print(cost)
    print(*answer)