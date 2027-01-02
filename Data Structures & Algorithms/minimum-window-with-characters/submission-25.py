class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        position = []
        u = dict.fromkeys(t,0)
        ut = dict.fromkeys(t,0)
        right = set()
        for i in range(len(t)):
            ut[t[i]] += 1 
        t = set(t)
        result = []
        for r in range(len(s)):
            if s[r] in t:
                u[s[r]] += 1
                position.append(r)
                if u[s[r]] >= ut[s[r]]:
                    right.add(s[r])
                    if right == t:
                        while u[s[position[0]]] > ut[s[position[0]]]:
                            u[s[position[0]]] -= 1
                            position.pop(0)
                        result.append(s[position[0]:r+1])
        result = [""] if not result else result
        return min(result, key=len)