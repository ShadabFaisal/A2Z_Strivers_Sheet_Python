class Solution:
    # Updates the matrix after zeroing affected rows and columns.
    def setZeroesBrute(self, matrix: list[list[int]]) -> None:
        rows: int = len(matrix)

        if rows == 0:
            return

        cols: int = len(matrix[0])
        original: list[list[int]] = [row[:] for row in matrix]

        for row in range(rows):
            for col in range(cols):
                if original[row][col] == 0:
                    # Zero out the entire row
                    for c in range(cols):
                        matrix[row][c] = 0
                    # Zero out the entire column
                    for r in range(rows):
                        matrix[r][col] = 0

    def setZeroesBetter(self, matrix: list[list[int]]) -> None:
        rows: int = len(matrix)
 
        # An empty matrix has no row or column to update.
        if rows == 0:
            return
 
        cols: int = len(matrix[0])
        zero_rows: list[bool] = [False] * rows
        zero_cols: list[bool] = [False] * cols

        for row in range(rows):
            for col in range(cols):
                if matrix[row][col] == 0:
                    zero_rows[row] = True
                    zero_cols[col] = True

        for row in range(rows):
            for col in range(cols):
                # A cell becomes zero when its row or column was marked.
                if zero_rows[row] or zero_cols[col]:
                    matrix[row][col] = 0

    def setZeroesOptimal(self, matrix: list[list[int]]) -> None:
        rows: int = len(matrix)
     
            # An empty matrix has no row or column to update.
        if rows == 0:
            return
     
        cols: int = len(matrix[0])
        first_row_zero: bool = False
        first_col_zero: bool = False
 
        # Check whether the first row must be cleared later.
        for col in range(cols):
            # A zero in the first row must be remembered before markers change it.
            if matrix[0][col] == 0:
                first_row_zero = True

        for row in range(rows):
            if matrix[row][0] == 0:
                first_col_zero = True

        for row in range(1,rows):
            for col in range(1,cols):
                if matrix[row][col]==0:
                    matrix[row][0]=0
                    matrix[0][col]=0

        for row in range(1, rows):
            for col in range(1, cols):
                # A zero row marker or column marker clears this cell.
                if matrix[row][0] == 0 or matrix[0][col] == 0:
                    matrix[row][col] = 0

        if first_row_zero:
            for col in range(cols):
                matrix[0][col] = 0

        if first_col_zero:
            for row in range(rows):
                matrix[row][0] = 0


        
def print_matrix(matrix: list[list[int]]) -> None:
    # Print each row on a separate line.
    for row in matrix:
        print_row(row)


def print_row(row: list[int]) -> None:
    print(" ".join(str(value) for value in row))

# Driver code
def main() -> None:
    matrix: list[list[int]] = [
        [1, 2, 0, 4],
        [5, 6, 7, 8],
        [9, 0, 11, 12],
        [13, 14, 15, 16],
    ]
 
    # instance for class Solution
    sol: Solution = Solution()
    sol.setZeroesOptimal(matrix)
    print_matrix(matrix)
 
 
# Start the driver only when this file is executed directly.
if __name__ == "__main__":
    main()