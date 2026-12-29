class Solution:
    def maxProfit(self, a: list[int]) -> int:
        curr = a[0]
        total = 0
        n = len(a)

        for i in range(1, n):
            if a[i] > curr:
                total += (a[i]-curr)
                
            curr = a[i]

        return total