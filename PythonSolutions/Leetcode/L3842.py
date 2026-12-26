class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        mem = [0] * 101
        for bulb in bulbs:
            mem[bulb] ^= 1
        return [i for i, v in enumerate(mem) if v]