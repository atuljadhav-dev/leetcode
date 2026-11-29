class Solution:
    def search(self, nums: list[int], target: int) -> int:
        low=0
        high=len(nums)-1
        while low<=high:
            mid=(low+high)//2
            n=nums[mid]
            if n==target:
                return mid
            elif target >n:
                low=mid+1
            else:
                high=mid-1
        return -1