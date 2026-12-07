class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        res = 0
        i = 0
        n = len(hamsters)
        while i < n:
            x = hamsters[i]
            if x == "H":
                if i < n - 1 and hamsters[i + 1] == ".":
                    res += 1
                    i += 3
                elif i > 0 and hamsters[i - 1] == ".":
                    res += 1
                    i += 1
                else:
                    return -1
            else:
                i += 1
        return res
                