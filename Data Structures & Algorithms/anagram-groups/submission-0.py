class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
            L = []
            if len(strs) <= 1: 
                L.append(strs)
                return L

            dic1: dict[str,list[str]] = {}
            for i in range (len(strs)): 
                key = "".join(sorted(strs[i]))
                if key not in dic1: 
                    dic1[key] = []
                dic1[key].append(strs[i])

            keys = list(dic1.keys())   
            for i in range(len(keys)): 
                L.append(dic1[keys[i]])
            return L