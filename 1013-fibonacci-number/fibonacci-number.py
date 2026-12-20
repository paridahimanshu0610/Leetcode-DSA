class Solution:
    def calc(self, n, dp):
        if n <= 1:
            dp[n] = n
            return n
        
        if dp[n] is not None:
            return dp[n]
        
        dp[n] = self.calc(n-1, dp) + self.calc(n-2, dp)
        return dp[n]

    def fib(self, n: int) -> int:
        if n == 0:
            return 0
            
        prev1, prev2 = 0, 1

        for i in range(2, n+1):
            curr = prev1+prev2
            prev1, prev2 = prev2, curr

        return prev2