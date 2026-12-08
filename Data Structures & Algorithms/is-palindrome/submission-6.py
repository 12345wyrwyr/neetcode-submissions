class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        flag = 1
        i = 0
        j = len(s)-1
        while i<j:
            if not (s[i].isascii() and s[i].isalnum()):
                i += 1
                continue
            if not (s[j].isascii() and s[j].isalnum()):
                j -= 1
                continue
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True
