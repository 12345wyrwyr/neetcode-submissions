class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in nums:
            x = nums.index(i)
            nums[x] = None
            if target - i in nums:
                return [x, nums.index(target - i)] 