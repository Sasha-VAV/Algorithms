class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        res = 0
        n = len(nums)
        stack = deque()

        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] >= nums[i]):
                mid = stack.pop()
                left = -1 if not stack else stack[-1]
                res -= nums[mid] * (mid - left) * (i - mid)
            stack.append(i)
        stack.clear()

        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] <= nums[i]):
                mid = stack.pop()
                left = -1 if not stack else stack[-1]
                res += nums[mid] * (mid - left) * (i - mid)
            stack.append(i)
        return res