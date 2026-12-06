class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = []
        str_user = {}
        for i in strs:
            j = ''.join(sorted(i))
            if j not in str_user:
                str_user[j] = len(str_user)
                output.append([])
                output[len(str_user) - 1].append(i)
            else:
                output[str_user[j]].append(i)
        return output
            