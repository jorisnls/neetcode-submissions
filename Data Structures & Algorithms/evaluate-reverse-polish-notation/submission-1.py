class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = '+-*/'
        stack = []
        for x in tokens:
            if x in ops:
                n2 = stack.pop()
                n1 = stack.pop()
                if x == '+':
                    stack.append(n1 + n2)
                elif x == '-':
                    stack.append(n1 - n2)
                elif x == '*':
                    stack.append(n1 * n2)
                elif x == '/':
                    stack.append(int(n1 / n2))
            else:
                stack.append(int(x))

        return stack.pop()  

        