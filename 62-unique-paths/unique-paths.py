class Solution:
    def totalPaths(self, ii, jj, dp):
        if ii == 0 or jj == 0:
            dp[ii][jj] = 1
            return 1

        if dp[ii][jj] is not None:
            return dp[ii][jj]
        
        dp[ii][jj] = self.totalPaths(ii-1, jj, dp) + self.totalPaths(ii, jj-1, dp)

        return dp[ii][jj]

    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[None]*n for _ in range(m)]

        return self.totalPaths(m-1, n-1, dp)