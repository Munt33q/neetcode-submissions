class Solution:

    def encode(self, strs: List[str]) -> str:
            L = ""
            j = "#"
            for i in range(len(strs)): 
                L += str(len(strs[i]))+j+strs[i]
            return L
    def decode(self, s: str) -> List[str]:
            L = []
            i = 0
            while i < len(s): 
                j = i

                while s[j] != "#":
                    j+=1
                length = int(s[i:j])
                L.append(s[j+1:j+1+length])
                i = j+length+1

            return L