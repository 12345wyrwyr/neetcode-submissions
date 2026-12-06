class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = []
        dic = {}
        count = {}
        for i in strs:
            count = ''.join(sorted(i))
            if dic.get(count) == None:
                dic[count] = [i]
            else:
                dic[count].append(i)
        for i,j in dic.items():
            output.append(j)
        return output
            