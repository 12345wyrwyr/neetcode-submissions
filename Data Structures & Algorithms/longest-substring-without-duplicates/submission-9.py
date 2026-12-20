class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        count = [0]*128
        result = 0
        while r < len(s):
            if count[ord(s[r])] == 0:
                count[ord(s[r])] += 1
                r+=1
                result = max(result,r-l)
            else:
                while count[ord(s[r])] != 0:
                    count[ord(s[l])] -= 1
                    l+=1
        return result