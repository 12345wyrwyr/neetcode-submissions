class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False
        i = 0
        while(len(s)):
            if s[0] == t[0]:
                s = s[1:]
                t = t[1:]
                i = 0
            else:
                t = t[1:] + t[:1]
                i = i + 1
                if i == len(t):
                    return False
        return True