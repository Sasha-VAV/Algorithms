class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        balances = [0] * (n + 1)
        balance = 0
        dark_1 = SortedSet()
        dark_2 = SortedSet()
        for i, v in enumerate(lights):
            if v > 0:
                balances[min(n, i + v + 1)] -= 1
                balances[i] += 1
            balance += balances[i]
            if balance == 0:
                dark_1.add(i)
        balances = [0] * (n + 1)
        balance = 0
        for i in range(n - 1, -1, -1):
            v = lights[i]
            if v > 0:
                balances[max(0, i - v)] -= 1
                balances[i + 1] += 1
            balance += balances[i + 1]
            if balance == 0:
                dark_2.add(i)
        res = 0
        lights = set()
        for i in dark_1.intersection(dark_2):
            if i not in lights:
                res += 1
                lights.add(i + 1)
                lights.add(i + 2)
            else:
                lights.remove(i)

        return res