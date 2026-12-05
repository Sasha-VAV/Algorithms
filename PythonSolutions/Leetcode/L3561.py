A_POS = ord("a")
ALPHABET = list(chr(i + A_POS) for i in range(26))
def is_close(a, b):
    x = ord(a) - A_POS
    return ALPHABET[x - 1] == b or ALPHABET[(x + 1) % 26] == b
        

class Solution:
    def resultingString(self, s: str) -> str:
        stack = deque()
            
        for c in s:
            if stack and is_close(c, stack[-1]):
                stack.pop()
                continue
            stack.append(c)
        return "".join(stack)