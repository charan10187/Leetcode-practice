class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        result = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    # Find bottom boundary
                    bottom = r
                    while bottom + 1 < m and land[bottom + 1][c] == 1:
                        bottom += 1

                    # Find right boundary
                    right = c
                    while right + 1 < n and land[r][right + 1] == 1:
                        right += 1

                    result.append([r, c, bottom, right])

                    # Mark rectangle as visited
                    for i in range(r, bottom + 1):
                        for j in range(c, right + 1):
                            land[i][j] = 0

        return result