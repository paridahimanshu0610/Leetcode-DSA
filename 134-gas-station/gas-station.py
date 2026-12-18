class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n = len(gas)
        start_posns = set(list(range(n)))

        start = 0
        while len(start_posns) > 0 and start in start_posns:
            curr_cap = 0
            covered = True
            for i in range(start, start+n+1):
                idx = i % n
                if idx in start_posns:
                    start_posns.remove(idx)
                curr_cap = (curr_cap + gas[idx])-cost[idx]

                if curr_cap < 0:
                    covered = False
                    start = (idx+1)%n
                    break

            if covered:
                return start

        return -1