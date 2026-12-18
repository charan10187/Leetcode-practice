class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

        # two pointer 
        row = len(matrix)
        cols = len(matrix[0])

        left = 0
        right = row * cols - 1

        while left <= right:

            mid = (left + right) // 2
            row = mid // cols
            col = mid % cols
            value = matrix[row][col]
            
            if value == target:
                return True
            elif target < value:
                right =mid-1
            else:
                left= mid+1
        return False
