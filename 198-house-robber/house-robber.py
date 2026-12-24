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
        if n == 1:
            return a[0]

        prev1 = a[0]
        prev2 = max(a[1], a[0])

        for idx in range(2, n):
            prev1, prev2 = prev2, max(prev2, a[idx] + prev1)

        return prev2