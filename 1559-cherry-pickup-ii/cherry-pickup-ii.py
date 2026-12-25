class Solution:
    def soFar(self, i, j, k, a, dp):
        if dp[i][j][k] is not None:
            return dp[i][j][k]

        if i == len(a)-1:
            if j == k:
                dp[i][j][k] = a[i][j]
            else:
                dp[i][j][k] = a[i][j]+a[i][k]
            return dp[i][j][k]
        
        curr = a[i][j] if j == k else (a[i][j]+a[i][k])
        maxGain = float("-inf")

        for jj in range(j-1, j+2):
            if (jj < 0 or jj >= len(a[0])):
                continue 
            for kk in range(k-1, k+2):
                if (kk < 0 or kk >= len(a[0])):
                    continue
                maxGain = max(maxGain, self.soFar(i+1, jj, kk, a, dp)) 
        
        dp[i][j][k] = curr+maxGain

        return dp[i][j][k]
            
    def cherryPickup(self, a: list[list[int]]) -> int:
        m, n = len(a), len(a[0])
        dp = [[None]*n for _ in range(n)]

        for j in range(n):
            for k in range(n):
                if j == k:
                    dp[j][k] = a[m-1][j]
                else:
                    dp[j][k] = a[m-1][j]+a[m-1][k]
        
        for i in range(m-2, -1, -1):
            temp = [[None]*n for _ in range(n)]
            for j in range(n):
                for k in range(n):
                    curr = a[i][j] if j == k else (a[i][j]+a[i][k])
                    maxGain = float("-inf")

                    for jj in range(j-1, j+2):
                        if (jj < 0 or jj >= len(a[0])):
                            continue 
                        for kk in range(k-1, k+2):
                            if (kk < 0 or kk >= len(a[0])):
                                continue
                            maxGain = max(maxGain, dp[jj][kk]) 
        
                    temp[j][k] = curr+maxGain
            dp = temp

        return dp[0][n-1]