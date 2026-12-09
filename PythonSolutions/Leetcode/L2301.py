class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        graph = defaultdict(list)
        for x, y in mappings:
            graph[x].append(y)
        regexp = []
        for c in sub:
            regexp.append("[")
            regexp.append(c)
            for c in graph[c]:
                regexp.append(c)
            regexp.append("]")
        regexp = "".join(regexp)
        return re.search(regexp, s) is not None