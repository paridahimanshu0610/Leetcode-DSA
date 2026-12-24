class Solution:
    def robStraight(self, a: list[int]) -> int:
        n = len(a)
        if n == 1:
            return a[0]

        prev1 = a[0]
        prev2 = max(a[1], a[0])

        for idx in range(2, n):
            prev1, prev2 = prev2, max(prev2, a[idx] + prev1)

        return prev2

    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        return max(self.robStraight(nums[:-1]), self.robStraight(nums[1:]))
        