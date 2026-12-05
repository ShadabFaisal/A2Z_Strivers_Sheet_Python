class Solution:
    def sum_of_first_N_numbers(self, i: int, n: int) -> int:
        if i > n:
            return 0

        return i + self.sum_of_first_N_numbers(i + 1, n)

if __name__ == "__main__":
    n = 3
 
    solution = Solution()
    result = solution.sum_of_first_N_numbers(1, n)
    print(result)