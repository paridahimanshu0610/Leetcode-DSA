class Solution:
    def soFar(self, i, j, a, dp):
        if dp[i][j] is not None:
            return dp[i][j]

        if i == 0:
            dp[i][j] = a[i][j]
            return a[i][j]

        minSum = float("inf")
        for jj in range(j-1, j+2, 1):
            if jj < 0 or jj >= len(a[0]):
                continue
            minSum = min(minSum, a[i][j] + self.soFar(i-1, jj, a, dp))
        dp[i][j] = minSum

        return minSum

    def minFallingPathSum(self, a: list[list[int]]) -> int:
        m, n = len(a), len(a[0])
        dp = a[0].copy()

        for i in range(1, m):
            temp = [None]*n
            for j in range(n):
                minSum = float("inf")
                for jj in range(j-1, j+2, 1):
                    if jj < 0 or jj >= n:
                        continue
                    minSum = min(minSum, a[i][j] + dp[jj])                    
                temp[j] = minSum
            dp = temp

        return min(dp) 