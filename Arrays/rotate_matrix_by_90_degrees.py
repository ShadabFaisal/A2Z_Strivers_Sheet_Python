class Solution:
    def rotate_image(self, matrix: list[list[int]]):
        n: int =len(matrix)

        for i in range(n-1):
            for j in range(i+1,n):
                matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]

        for i in range(n):
            matrix[i].reverse()

    def print_matrix(self, matrix: list[list[int]]):
        for row in matrix:
            print(row)


# Driver code
def main() -> None:
    matrix: list[list[int]] = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16],
    ]
 
    # instance for class Solution
    sol: Solution = Solution()
 
    sol.rotate_image(matrix)
    sol.print_matrix(matrix)
 
 
# Run the driver only when this file is executed directly.
if __name__ == "__main__":
    main()
