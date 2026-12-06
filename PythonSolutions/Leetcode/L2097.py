class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        balances = defaultdict(int)
        graph = defaultdict(list)
        for x, y in pairs:
            balances[x] -= 1
            balances[y] += 1
            graph[x].append(y)
        
        start = pairs[0][0]
        for k, v in balances.items():
            if v == -1:
                start = k
                break
        stack = deque([start])
        res = [None] * len(pairs)
        prev_node = -1
        write_idx = len(pairs) - 1
        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                stack.pop()
                if prev_node != -1:
                    res[write_idx] = [node, prev_node]
                    write_idx -= 1
                prev_node = node
        return res