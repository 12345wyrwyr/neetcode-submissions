class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums ==[]:
            return 0
        lib = {}
        nums_set = set(nums)
        num_user = []
        for i in nums:
            if i in nums_set:
                lib[i] = 1+lib.get(i+1,0)+lib.get(i-1,0)
                lib[i - lib.get(i-1,0)] = lib[i]
                lib[i + lib.get(i+1,0)] = lib[i]
                nums_set.remove(i)
        return max(lib.values())