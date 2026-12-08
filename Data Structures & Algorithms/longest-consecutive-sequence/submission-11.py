class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums ==[]:
            return 0
        lib = {}
        nums_set = set(nums)
        for i in nums:
            if i in nums_set:
                lib[i] = lib.get(i,0)+1
                l = 0
                r = 0
                while i+l in lib:
                    l+=1
                while i-r in lib:
                    r+=1
                lib[i] += l + r -2
                nums_set.remove(i)
                
        return max(lib.values())