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
        dp = a[0].copy()
        total = sum(dp)

        for i in range(1, m):
            temp = [None]*n
            temp[0] = 1 if a[i][0] == 1 else 0
            total += temp[0] 
            for j in range(1, n):
                if a[i][j] == 0:
                    temp[j] = 0
                elif a[i-1][j] == 0 or a[i][j-1] == 0 or a[i-1][j-1] == 0:
                    temp[j] = 1
                else:
                    temp[j] = 1 + min(dp[j], temp[j-1], dp[j-1])
                total += temp[j]

            dp = temp
            
        return total