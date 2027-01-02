class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        df = list(set(s))
        ma = 0
        for i in range(len(df)):
            word = df[i]
            l = 0
            count = 0
            for r in range(len(s)):
                if s[r] == word:
                    count += 1
                if (count + k) < (r-l+1):
                    if s[l] == word:
                        count -= 1
                    l += 1
                ma = max(ma,r-l+1)
        return ma

                        
            