class Solution:
    def currLooted(self, idx, a, dp):
        if idx == 0:
            dp[idx] = a[0]
            return dp[idx]
        elif idx == 1:
            dp[idx] = max(a[0], a[1])
            return dp[idx]

        if dp[idx] is not None:
            return dp[idx]

        dp[idx] = max(self.currLooted(idx-1, a, dp), a[idx] + self.currLooted(idx-2, a, dp))

        return dp[idx]

    def rob(self, a: list[int]) -> int:
        n = len(a)
        dp = [None]*n
        return self.currLooted(n-1, a, dp)