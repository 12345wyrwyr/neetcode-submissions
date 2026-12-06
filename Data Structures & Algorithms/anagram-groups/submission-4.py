class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = []
        dic = {}
        count = [0 for i in range(26)]
        for i in strs:
            for j in i:
                count[ord(j) - ord('a')] = count[ord(j) - ord('a')] + 1
            if dic.get(tuple(count)) == None:
                dic[tuple(count)] = [i]
            else:
                dic[tuple(count)].append(i)
            count = [0 for i in range(26)]
        for i,j in dic.items():
            output.append(j)
        return output
            