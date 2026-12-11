import heapq

class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        a = [[tasks[i][0], tasks[i][1], i] for i in range(len(tasks))]
        a.sort()
        res = []

        idx = 0
        currTime = a[idx][0]

        heap = []
        while idx < len(a) and a[idx][0] <= currTime:
            heapq.heappush(heap, (a[idx][1], a[idx][2]))
            idx += 1
        
        while len(heap) != 0:
            pTime, currIdx = heapq.heappop(heap)
            res.append(currIdx)
            currTime += pTime

            if len(heap) == 0 and idx < len(a):
                currTime = max(a[idx][0], currTime)

            while idx < len(a) and a[idx][0] <= currTime:
                heapq.heappush(heap, (a[idx][1], a[idx][2]))
                idx += 1

        return res