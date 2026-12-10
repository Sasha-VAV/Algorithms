class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        lut = dict()
        for i, num in enumerate(nums):
            lut[num] = i
        for x, y in operations:
            i = lut[x]
            lut.pop(x)
            nums[i] = y
            lut[y] = i
        return nums