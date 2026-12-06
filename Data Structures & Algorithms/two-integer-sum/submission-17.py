class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in nums:
            x = nums.index(i)
            if target - i in nums[x+1:]:
                y = nums[x+1:].index(target - i)
                return [x, x + y + 1] 