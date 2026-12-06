class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_new = [target - i for i in nums]
        for i in nums:
            if i in nums_new:
                if nums.index(i) == nums_new.index(i):
                    nums_new = [None for k in range(nums.index(i)+1)] + nums_new[nums.index(i)+1:]
                else:
                    return [nums.index(i), nums_new.index(i)] 