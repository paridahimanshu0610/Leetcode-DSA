class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        track = {}
        for i in range(len(s)):
            track[s[i]] = i
        
        res = []
        start = currEnd = 0
        for i in range(len(s)):
            currEnd = max(currEnd, track[s[i]])
            if currEnd == i:
                res.append(currEnd-start+1)
                start = currEnd+1

        return res  