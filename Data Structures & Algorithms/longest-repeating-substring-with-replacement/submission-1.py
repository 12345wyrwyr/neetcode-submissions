class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ss = set(s)
        d = dict.fromkeys(ss, 0)
        l = 0
        for r in range(len(s)):
            d[s[r]] += 1   
            if max(d.values()) + k < (r-l+1):
                d[s[l]] -=1
                l+=1
        return r-l+1

                        
            