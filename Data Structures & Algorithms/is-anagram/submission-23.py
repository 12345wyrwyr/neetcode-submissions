class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False
        i = 0
        t0 = t
        while(len(s)):
            while s[:i+1] == t[:i+1]:
                i = i + 1
                if i > len(s):
                    break
            if i > 0:
                s = s[i:]
                t = t[i:]
                i = 0
                t0 = t
            else:
                t = t[1:] + t[:1]
                if t0 == t:
                    return False        
        return True