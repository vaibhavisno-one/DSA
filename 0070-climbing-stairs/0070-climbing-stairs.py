class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        
        def helper(step: int) -> int:
            if step in memo:
                return memo[step]
            if step <= 3:
                return step
            
            memo[step] = helper(step - 1) + helper(step - 2)
            return memo[step]
        
        return helper(n)
