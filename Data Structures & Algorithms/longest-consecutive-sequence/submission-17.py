class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lib = {}
        max_len = 0

        for i in nums:
            if i not in lib:
                left = lib.get(i - 1, 0)
                right = lib.get(i + 1, 0)

                lib[i] = 1 + left + right
                lib[i - left] = lib[i]
                lib[i + right] = lib[i]

                max_len = max(max_len, lib[i])

        return max_len