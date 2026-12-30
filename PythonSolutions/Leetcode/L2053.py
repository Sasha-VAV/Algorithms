class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counter = Counter(arr)
        uniques = (c for c, v in counter.items() if v == 1)
        return next(islice(uniques, k - 1, k), "")