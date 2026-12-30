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
        n = len(a)
        dp = [[None, None] for _ in range(n+1)]
        dp[n] = [0, 0]

        for idx in range(n-1, -1, -1):
            dp[idx][1] = max(-a[idx] + dp[idx+1][0], dp[idx+1][1])
            dp[idx][0] = max(a[idx] + dp[idx+1][1], dp[idx+1][0])

        return dp[0][1]