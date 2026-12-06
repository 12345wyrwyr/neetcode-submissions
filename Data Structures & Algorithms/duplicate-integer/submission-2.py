class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        nums_stored = {}
        for i in nums:
            nums_stored[i] = nums_stored.get(i, 0) + 1
            if nums_stored[i] == 2:
                return True
        return False
            