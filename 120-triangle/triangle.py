class Solution:
    def soFar(self, i, j, a):
        if i == 0:
            return a[i][j]

        minSum = float("inf")
        for jj in range(j-1, j+1):
            if jj < 0 or jj >= len(a[i-1]):
                continue
            minSum = min(minSum, a[i][j]+self.soFar(i-1, jj, a))

        return minSum

    def minimumTotal(self, a: list[list[int]]) -> int:
        m = len(a)
        dp = a[0].copy()

        for i in range(1, m):
            n = len(a[i])
            temp = [None]*n
            for j in range(n):
                minSum = float("inf")
                for jj in range(j-1, j+1):
                    if jj < 0 or jj >= len(a[i-1]):
                        continue
                    minSum = min(minSum, a[i][j] + dp[jj])
                temp[j] = minSum
            dp = temp

        return min(dp)