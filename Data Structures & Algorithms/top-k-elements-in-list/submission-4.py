class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numlist = [[] for _ in range(len(nums) + 1)]
        tgt = {}
        result = []
        for i in nums:
            tgt[i] = tgt.get(i, 0) + 1
        for i,j in tgt.items():
            numlist[j].append(i)
        for i in range(len(numlist) - 1, 0, -1):
            for j in numlist[i]:
                result.append(j)
                if len(result) == k:
                    return result