class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        possible = {0}

        for stone in stones:
            possible |= {x + stone for x in possible}

        total = sum(stones)
        return min(abs(total - 2 * s) for s in possible)
