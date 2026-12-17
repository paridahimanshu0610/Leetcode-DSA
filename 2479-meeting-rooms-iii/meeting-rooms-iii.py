import heapq

class Solution:
    def mostBooked(self, n: int, a: list[list[int]]) -> int:
        a.sort()
        hp = []
        heapq.heappush(hp, (a[0][1], 0)) # (end time, meeting room index)
        track = {i:0 for i in range(n)}
        track[0] = 1
        freeRoom = list(range(1, n))
        heapq.heapify(freeRoom)

        for i in range(1, len(a)):
            temp = a[i]
            while len(hp) > 0 and temp[0] >= hp[0][0]:
                _, currRoomIdx = heapq.heappop(hp)
                heapq.heappush(freeRoom, currRoomIdx)            

            if len(freeRoom) > 0:
                roomIdx = heapq.heappop(freeRoom)
                heapq.heappush(hp, (temp[1], roomIdx))
                track[roomIdx] += 1
            else:
                lastMeetingEndTime, roomIdx = heapq.heappop(hp)
                currMeetingEndTime = lastMeetingEndTime + (temp[1]-temp[0])
                heapq.heappush(hp, (currMeetingEndTime, roomIdx))
                track[roomIdx] += 1

        currCnt, res = 0, 0
        for idx, cnt in track.items():
            if cnt > currCnt:
                currCnt = cnt
                res = idx

        return res