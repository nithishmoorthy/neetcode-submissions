class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        d = {}
        
        for i in strs:
            j = tuple(sorted(i))
            if j not in d:
                d[j] = []
                d[j].append(i)
            else:
                d[j].append(i)
        return list(d.values())