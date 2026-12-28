class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        while l<r-1:
            p = (r-l)//2 + l
            if nums[l] < nums[p]:
                if nums[l] <= target <= nums[p]:
                    r = p
                else:
                    l = p
            elif nums[p] < nums[r]:
                if nums[p] <= target <= nums[r]:
                    l = p
                else:
                    r = p
        if nums[l] == target:
            return l
        elif nums[r] == target:
            return r
        else:
            return -1
                    