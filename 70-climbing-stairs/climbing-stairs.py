class Solution:
    def numWays(self, n, dp):
        if n <= 1:
            dp[n] = 1
            return 1

        if dp[n] is not None:
            return dp[n]

        dp[n] = self.numWays(n-1, dp) + self.numWays(n-2, dp)

        return dp[n]

    def climbStairs(self, n: int) -> int:
        dp = [None]*(n+1)
        dp[0] = 1
        dp[1] = 1

        for i in range(2, n+1):
            dp[i] = dp[i-1] + dp[i-2]

        return dp[n]