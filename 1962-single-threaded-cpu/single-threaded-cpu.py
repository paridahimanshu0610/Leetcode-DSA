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
                # Moving ahead in time
                currTime = max(a[idx][0], currTime)

            # In this while loop, we are inserting the array's elements "conditionally".
            # Now, for this questions, we must ensure that all elements are inserted.
            # So, if any "condition" (here, a[idx][0] > currTime) leads to the non-insertion
            # of the elements then we should handle that case.
            # Think of this like a real world senario where the next available task is too ahead in the future 
            while idx < len(a) and a[idx][0] <= currTime:
                heapq.heappush(heap, (a[idx][1], a[idx][2]))
                idx += 1

        return res