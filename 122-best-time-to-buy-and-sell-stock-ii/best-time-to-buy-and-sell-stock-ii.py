class Solution:
    def fromThisPoint(self, idx, buy, a, dp):
        if idx == len(a):
            return 0

        if dp[idx][buy] is not None:
            return dp[idx][buy]

        if buy == 1:
            profit = max(-a[idx] + self.fromThisPoint(idx+1, 0, a, dp), self.fromThisPoint(idx+1, 1, a, dp))
        else:
            profit = max(a[idx] + self.fromThisPoint(idx+1, 1, a, dp), self.fromThisPoint(idx+1, 0, a, dp))

        dp[idx][buy] = profit
        return profit

    def maxProfit(self, a: list[int]) -> int:
        dp = [[None, None] for _ in range(len(a))]

        return self.fromThisPoint(0, 1, a, dp)