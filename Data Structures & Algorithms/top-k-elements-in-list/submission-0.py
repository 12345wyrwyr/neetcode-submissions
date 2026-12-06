class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            freq[i] = freq.get(i, 0)  + 1
        freq = dict(sorted(freq.items(), key=lambda x: x[1]))
        return list(freq.keys())[len(freq) - k:]