class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        
        state = [0] * 101

        for bulb in bulbs:
            if state[bulb] == 0:
                state[bulb] = 1
            else:
                state[bulb] = 0

        result = []

        for i in range(1, 101):
            if state[i] == 1:
                result.append(i)

        return result