class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        diff = [0] * (n + 1)

        # Step 1: Mark existing light coverage
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        # Step 2: Find dark positions
        visible = [False] * n
        current = 0

        for i in range(n):
            current += diff[i]

            if current > 0:
                visible[i] = True

        # Step 3: Install minimum additional bulbs
        count = 0
        i = 0

        while i < n:
            if visible[i]:
                i += 1
            else:
                count += 1

                # Place bulb as far right as possible
                pos = min(i + 1, n - 1)

                # New bulb covers through pos + 1
                i = pos + 2

        return count