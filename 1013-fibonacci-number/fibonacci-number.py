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
        dp = [None]*(n+1)

        return self.calc(n, dp)