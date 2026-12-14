class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        L = [0]*len(temperatures)
        stack = []
        stack.append(0)
        for i in range(1,len(temperatures)):
            t = stack[-1] 
            if temperatures[t]<temperatures[i]:
                temp = stack.pop()
                L[temp] = i - temp
            while len(stack) > 0:
                t = stack[-1] 
                if temperatures[t] < temperatures[i]:
                    temp = stack.pop()
                    L[temp] = i - temp
                else: 
                    break
            stack.append(i)
       
        return L

                
       

