class Solution:

    def encode(self, strs: List[str]) -> str:
            L = ""
            j = "K&(@)."
            for i in range(len(strs)): 
                L += j+strs[i]
            return L
    def decode(self, s: str) -> List[str]:
            L = s.split("K&(@).")
            L = L[1:]
            return L