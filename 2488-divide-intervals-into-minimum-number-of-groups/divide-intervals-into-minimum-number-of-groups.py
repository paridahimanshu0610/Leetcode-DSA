import heapq

class Solution:
    def minGroups(self, a: list[list[int]]) -> int:
        a.sort()
        hp = []
        heapq.heappush(hp, a[0][1])

        for i in range(1, len(a)):
            if hp[0] < a[i][0]:
                heapq.heappop(hp)
            heapq.heappush(hp, a[i][1])

        return len(hp)