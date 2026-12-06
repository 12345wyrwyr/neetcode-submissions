class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_new = [target - i for i in nums]
        for i in nums:
            nums_new[nums.index(i)] = None
            if i in nums_new:
                return [nums.index(i), nums_new.index(i)] 