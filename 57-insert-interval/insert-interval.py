class Solution:
    def insert(self, a: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        res = []

        def isOverlap(currInterval, targetInterval):
            return (targetInterval[0] <= currInterval[0] <= targetInterval[1]) or (targetInterval[0] <= currInterval[1] <= targetInterval[1]) or ((currInterval[0] < targetInterval[0]) and (currInterval[1] > targetInterval[1]))

        curr = newInterval
        for i in range(len(a)):
            if isOverlap(curr, a[i]):
                curr = [min(curr[0], a[i][0]), max(curr[1], a[i][1])]
            else:
                if curr[1] < a[i][0]:
                    res.append(curr)
                    curr = a[i]
                else:
                    res.append(a[i])

        res.append(curr)

        return res