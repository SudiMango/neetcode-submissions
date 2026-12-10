class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, (len(matrix) * len(matrix[0])) - 1
        n = len(matrix[0])

        while l <= r:
            mid = ((r - l) // 2) + l

            num = matrix[mid // n][mid % n]
            if num == target:
                return True
            elif num < target:
                l = mid + 1
            else:
                r = mid - 1

        return False