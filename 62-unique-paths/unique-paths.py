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
        dp = [1]*n

        for ii in range(1, m):
            temp = [1]*n
            for jj in range(1, n):
                temp[jj] = dp[jj] + temp[jj-1]
            dp = temp

        return dp[n-1]