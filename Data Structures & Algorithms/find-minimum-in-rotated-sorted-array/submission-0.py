class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        for i in range(len(nums)):
            if nums[i] < nums[l]:
                return nums[i]
        return nums[l]