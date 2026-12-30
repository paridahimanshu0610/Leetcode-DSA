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
        dp = [[[None]*3 for _ in range(2)] for _ in range(len(a))]

        return self.fromThisPoint(a, 0, 1, 2, dp)