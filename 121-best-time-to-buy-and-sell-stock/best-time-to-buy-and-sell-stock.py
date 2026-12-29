class Solution:
    def maxProfit(self, a: list[int]) -> int:
        curr = a[0]
        res = -float("inf")

        for i in range(1, len(a)):
            if a[i] <= curr:
                curr = a[i]
            else:
                res = max(res, a[i]-curr)

        return res if res != -float("inf") else 0