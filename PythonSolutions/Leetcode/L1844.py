class Solution:
    def replaceDigits(self, s: str) -> str:
        source = None
        a_ord = ord('a')
        res = []

        for c in s:
            if c.isalpha():
                source = c
            else:
                c = chr((ord(source) + int(c) - a_ord) % 26 + a_ord)
            res.append(c)
        return "".join(res)