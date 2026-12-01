class Solution:
    def climbStairs(self, n: int) -> int:
        # copied from leetcode

        # n = 1 → 1 way
        # n = 2 → 2 ways
        if n <= 2:
            return n
        
        first, second = 1, 2    # ways to reach the previous two steps
        # To reach step n, you must come from either step n-1 or step n-2
        for i in range(3, n+1):
            first, second = second, first + second
        
        return second