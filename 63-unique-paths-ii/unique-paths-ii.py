class Solution:
    def soFar(self, ii, jj, a, dp):
        if dp[ii][jj] is not None:
            return dp[ii][jj]

        if a[ii][jj] == 1:
            dp[ii][jj] = 0
            return dp[ii][jj]
        elif ii==0 and jj==0:
            dp[ii][jj] = 0 if a[ii][jj] == 1 else 1
            return dp[ii][jj]

        if ii == 0:
            dp[ii][jj] = self.soFar(ii, jj-1, a, dp)
        elif jj == 0:
            dp[ii][jj] = self.soFar(ii-1, jj, a, dp)
        else:
            dp[ii][jj] = self.soFar(ii, jj-1, a, dp) + self.soFar(ii-1, jj, a, dp)

        return dp[ii][jj]   
        
    def uniquePathsWithObstacles(self, a: list[list[int]]) -> int:
        m, n = len(a), len(a[0])
        dp = [0]*n
        for jj in range(n):
            if a[0][jj] == 0:
                dp[jj] = 1
            else:
                break
        
        for ii in range(1, m):
            temp = [0]*n
            temp[0] = 0 if a[ii][0] == 1 else dp[0]
            for jj in range(1, n):
                temp[jj] = (temp[jj-1] + dp[jj]) if a[ii][jj] == 0 else 0
            dp = temp

        return dp[n-1]