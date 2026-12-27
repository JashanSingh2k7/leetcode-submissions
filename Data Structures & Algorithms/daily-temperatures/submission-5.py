class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        output = [0]*len(temperatures)

        for i in range(len(temperatures)):
            # calculating the index
            index = len(temperatures) - 1 - i
            
            # keep removing from stack while it is bigger and then compare
            while(len(stack) != 0 and temperatures[index] >= stack[-1][0]):
                stack.pop()
                
            if len(stack) != 0 and temperatures[index] < stack[-1][0]:
                output[index] = stack[-1][1] - index
                stack.append((temperatures[index], index))
            else: 
                output[index] = 0
                stack.append((temperatures[index], index))
        


        return output
            
           
            





        