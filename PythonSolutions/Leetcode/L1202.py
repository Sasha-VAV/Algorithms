class UnionFind:
    def __init__(self, n):
        self.parents = list(range(n))
        self.ranks = [0] * n

    def find(self, x):
        if self.parents[x] != x:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]
    
    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return
        if self.ranks[root_x] > self.ranks[root_y]:
            root_x, root_y = root_x, root_y
        self.parents[root_x] = root_y
        if self.ranks[root_x] == self.ranks[root_y]:
            self.ranks[root_y] += 1
        return

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        uf = UnionFind(len(s))
        for x, y in pairs:
            uf.union(x, y)
        heaps = defaultdict(list)
        for i, c in enumerate(s):
            root = uf.find(i)
            heapq.heappush(heaps[root], (c))
        
        res = [] * len(s)
        for i in range(len(s)):
            root = uf.find(i)
            res.append(heapq.heappop(heaps[root]))
        return "".join(res)