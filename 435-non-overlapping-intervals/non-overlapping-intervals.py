class Solution:
    def eraseOverlapIntervals(self, a: list[list[int]]) -> int:
        a.sort()
        curr = a[0]
        res = 0

        for i in range(1, len(a)):
            temp = a[i]
            # Overlap
            if temp[0] < curr[1]:
                curr = curr if curr[1] <= temp[1] else temp
                res += 1
            else:
                curr = temp

        return res