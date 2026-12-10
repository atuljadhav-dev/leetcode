class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        final_map = {}
        for old_val, new_val in reversed(operations):
            final_map[old_val] = final_map.get(new_val, new_val)
        return [final_map.get(num, num) for num in nums]
        # dt={}
        # for i in range(len(nums)):
        #     dt[nums[i]]=i
        # for i,j in operations:
        #     dt[j]=dt[i]
        #     nums[dt[i]]=j
        # return nums