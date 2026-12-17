class Solution:
    def merge(self, a: list[list[int]]) -> list[list[int]]:
        a.sort()
        curr = a[0]
        res = []

        for i in range(1, len(a)):
            temp = a[i]
            if temp[0] <= curr[1]:
                curr[1] = max(curr[1], temp[1])
            else:
                res.append(curr)
                curr = temp

        res.append(curr)

        return res