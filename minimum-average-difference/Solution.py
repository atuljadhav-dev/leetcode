class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        prefix = 0
        total = sum(nums)
        minDiff = float("inf")
        idx = 0
        for i in range(len(nums)):
            prefix += nums[i]
            total -= nums[i]
            n = max(1, len(nums) - i - 1)
            avgDiff = abs((prefix // (i + 1)) - (total // n))
            if avgDiff==0:
                return i
            if minDiff > avgDiff:
                minDiff = avgDiff
                idx = i
        return idx
