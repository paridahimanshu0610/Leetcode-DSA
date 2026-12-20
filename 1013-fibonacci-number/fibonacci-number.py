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
            
        dp = [None]*(n+1)
        dp[0] = 0
        dp[1] = 1

        for i in range(2, n+1):
            dp[i] = dp[i-1] + dp[i-2]

        return dp[n]