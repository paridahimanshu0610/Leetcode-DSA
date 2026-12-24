class Solution:
    def soFar(self, i, j, a, dp):
        if dp[i][j] is not None:
            return dp[i][j]

        if i == 0 or j == 0:
            dp[i][j] = 1 if a[i][j] == 1 else 0
            return dp[i][j]
        
        if a[i][j] == 0:
            dp[i][j] = 0
        elif a[i-1][j] == 0 or a[i][j-1] == 0 or a[i-1][j-1] == 0:
            dp[i][j] = 1
        else:
            dp[i][j] = 1 + min(self.soFar(i-1, j, a, dp), self.soFar(i, j-1, a, dp), self.soFar(i-1, j-1, a, dp))

        return dp[i][j]

    def countSquares(self, a: list[list[int]]) -> int:
        m, n = len(a), len(a[0])
        dp = [[None]*n for _ in range(m)]

        total = 0
        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):
                if dp[i][j] is not None:
                    total += dp[i][j]
                    continue
                else:
                    total += self.soFar(i, j, a, dp)

        return total