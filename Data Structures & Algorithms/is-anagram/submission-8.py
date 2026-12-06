class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word_s = {}
        word_t = {}
        for i in s:
            word_s[i] = word_s.get(i, 0) + 1
        for i in t:
            word_t[i] = word_t.get(i, 0) + 1
        if word_s != word_t:
            return False
        else:
            return True