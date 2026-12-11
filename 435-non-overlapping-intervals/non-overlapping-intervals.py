class Solution:
    def eraseOverlapIntervals(self, a: list[list[int]]) -> int:
        res = 0
        a.sort()
        curr = a[0]

        for i in range(1, len(a)):
            temp = a[i]
            if temp[0] >= curr[1]:
                curr = temp
            else:
                res += 1
                if temp[1] < curr[1]:
                    curr = temp

        return res