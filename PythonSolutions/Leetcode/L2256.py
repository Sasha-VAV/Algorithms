class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        left = 0
        right = sum(nums)
        n = len(nums)
        idx = -1
        res = float('inf')
        for i, x in enumerate(nums, start=1):
            left += x
            right -= x
            if i == n:
                curr = left / i
            else:
                curr = abs(math.floor(left / i) - math.floor(right / (n - i)))
            if curr < res:
                res = curr
                idx = i
        return idx - 1