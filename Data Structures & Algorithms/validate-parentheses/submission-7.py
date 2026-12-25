class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2:
            return False
        lib = []
        for i in s:
            if i == '(':
                lib.append(i)
            elif i == '[':
                lib.append(i)
            elif i == '{':
                lib.append(i)
            elif i == ')':
                if lib and lib[-1] == '(':
                    lib.pop(-1)
                else:
                    return False
            elif i == ']':
                if lib and lib[-1] == '[':
                    lib.pop(-1)
                else:
                    return False
            elif i == '}':
                if lib and lib[-1] == '{':
                    lib.pop(-1)
                else:
                    return False
        if lib:
            return False
        return True