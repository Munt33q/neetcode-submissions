class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) < 3: return int(tokens[0])
        stack = []
        for i in range(len(tokens)):
            if tokens[i] not in "+-*/": 
                stack.append(tokens[i])
            else: 
                token = tokens[i]
                b = int(stack.pop())
                a = int(stack.pop())
                if token == "+":
                    result = a + b
                elif token == "-":
                    result = a - b
                elif token == "*":
                    result = a * b
                elif token == "/":
                    result = int(a / b)
                stack.append(result)    
        return stack[-1]