class Solution:
    def isPalindrome(self, s: str) -> bool:
        c =""
        for i in range(len(s)): 
            if s[i].isalnum(): 
                c += s[i] 
        c = c.lower()
        length = len(c)
        for i in range(length//2):
            j = length-1-i 
            if (c[i] != c[j]):
                return False


        return True            