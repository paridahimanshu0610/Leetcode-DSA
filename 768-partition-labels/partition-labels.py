class Solution:
    def partitionLabels(self, s: str) -> list[int]:

        track = {}
        for i in range(len(s)):
            if s[i] not in track:
                track[s[i]] = [i, i]
            else:
                track[s[i]][1] = i

        track = list(track.values())

        curr = track[0]
        res = []

        for i in range(1, len(track)):
            temp = track[i]
            if temp[0] < curr[1]:
                curr = [curr[0], max(curr[1], temp[1])]
            else:
                res.append(curr[1]-curr[0]+1)
                curr = temp
        res.append(curr[1]-curr[0]+1)

        return res