class Solution:
    def isPalindrome(self, s: str) -> bool:

        result = list("".join(i.lower() for i in s if i.isascii() and i.isalnum()))
        for i in range(len(result)//2):
            if result[i] != result[len(result)-1-i]:
                return False
        return True