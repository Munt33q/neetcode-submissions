class Solution:
    def isValid(self, s: str) -> bool:
        dic = {"(": ")", "[": "]", "{": "}"}
        stack = []

        for i in range(len(s)): 
            if s[i] in dic: 
                stack.append(s[i])
            else:
                if not stack: 
                    return False 
                if dic[stack.pop()] != s[i]:
                    return False
        return len(stack) == 0
        