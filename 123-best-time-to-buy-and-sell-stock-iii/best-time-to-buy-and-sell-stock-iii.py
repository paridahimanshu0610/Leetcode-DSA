class Solution:
    def fromThisPoint(self, a, idx, canBuy, transLeft, dp):
        if idx >= len(a):
            return 0

        if dp[idx][canBuy][transLeft] is not None:
            return dp[idx][canBuy][transLeft]

        if transLeft == 0:
            dp[idx][canBuy][transLeft] = 0
            return 0

        if canBuy:
            maxProfit = max(-a[idx] + self.fromThisPoint(a, idx+1, 0, transLeft, dp), self.fromThisPoint(a, idx+1, 1, transLeft, dp))
        else:
            maxProfit = max(a[idx] + self.fromThisPoint(a, idx+1, 1, transLeft-1, dp), self.fromThisPoint(a, idx+1, 0, transLeft, dp))

        dp[idx][canBuy][transLeft] = maxProfit

        return maxProfit        

    def maxProfit(self, a: list[int]) -> int:
        n = len(a)
        dp = [[0]*3 for _ in range(2)] 

        for idx in range(n-1, -1, -1):
            temp = [[0]*3 for _ in range(2)] 
            for canBuy in range(2):
                for transLeft in range(3):
                    if transLeft == 0:
                        dp[canBuy][transLeft] = 0
                        continue

                    if canBuy:
                        maxProfit = max(-a[idx] + dp[0][transLeft], dp[1][transLeft])
                    else:
                        maxProfit = max(a[idx] + dp[1][transLeft-1], dp[0][transLeft])

                    temp[canBuy][transLeft] = maxProfit                    
            dp = temp

        return dp[1][2]