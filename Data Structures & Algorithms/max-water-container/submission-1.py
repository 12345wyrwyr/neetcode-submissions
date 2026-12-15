class Solution:
    def maxArea(self, heights: List[int]) -> int:
        lf = 0
        rt = len(heights)-1
        m0 = 0
        while lf < rt:
            m = (rt - lf) * min(heights[lf], heights[rt])
            if m > m0:
                m0 = m
            if heights[lf]<heights[rt]:
                lf += 1
            else:
                rt -= 1 
        return m0