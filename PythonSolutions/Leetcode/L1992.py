class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        n = len(land)
        m = len(land[0])
        shifts = [
            (0, 1),
            (1, 0)
        ]
        def dfs(i, j):
            if not 0 <= i < n or not 0 <= j < m or not land[i][j]:
                return -1, -1
            land[i][j] = 0
            i_max = i
            j_max = j
            for i_shift, j_shift in shifts:
                i_new, j_new = dfs(i + i_shift, j + j_shift)
                i_max = max(i_max, i_new)
                j_max = max(j_max, j_new)
            return i_max, j_max
        res = []
        for i in range(n):
            for j in range(m):
                i_end, j_end = dfs(i, j)
                if i_end != -1:
                    res.append([i, j, i_end, j_end])
        return res