class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums ==[]:
            return 0
        lib = {}
        num_user = []
        for i in nums:
            if not lib.get(i):
                lib[i] = 1+lib.get(i+1,0)+lib.get(i-1,0)
                lib[i - lib.get(i-1,0)] = lib[i]
                lib[i + lib.get(i+1,0)] = lib[i]
        return max(lib.values())