class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_new = {}
        a = 0
        for i in range(len(nums)):
            if nums[i] in nums_new:
                return [nums_new[nums[i]], i]
            nums_new[target - nums[i]] = a
            a = a + 1