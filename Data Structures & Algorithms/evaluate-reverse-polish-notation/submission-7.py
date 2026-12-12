class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in range(len(tokens)):
            op = tokens[i]
            if tokens[i] not in '+-*/':
                stack.append(int(tokens[i]))
            else:
                stack.append(tokens[i])
            
            
            if op == '+':
                stack.pop()
                val = int(stack.pop()) + int(stack.pop())
                
                stack.append(int(val))
            elif op == '-':
                stack.pop()
                val2 = int(stack.pop())
                val1 = int(stack.pop())
                val = val1 - val2
                
                stack.append(val)
            elif op == '*':
                stack.pop()
                val = int(stack.pop()) * int(stack.pop())
                
                stack.append(int(val))
            elif op == '/':
                stack.pop()
                val2 = int(stack.pop())
                val1 = int(stack.pop())
                val = val1 / val2
                
                stack.append(val)
            
        
        return int(stack[0])