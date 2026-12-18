class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        open = '({['
        pairs = {")": "(", "]": "[", "}": "{"}
        for c in s:
            if c in open:
                stack.append(c)
            else:
                if len(stack) == 0:
                    return False
                top = stack.pop()
                if top != pairs[c]:
                    return False
        return len(stack) == 0