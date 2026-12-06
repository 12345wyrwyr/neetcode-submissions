class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_new = []
        for i in range(len(nums)):
            if nums[i] in nums_new:
                return [nums_new.index(nums[i]), i]
            nums_new.append(target - nums[i])