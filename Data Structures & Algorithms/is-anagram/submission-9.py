class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word_s = ''.join(sorted(s))
        word_t = ''.join(sorted(t))
        if word_s != word_t:
            return False
        else:
            return True