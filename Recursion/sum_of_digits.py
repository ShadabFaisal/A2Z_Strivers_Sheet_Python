class Solution:
    def sum_of_digits(self, n: int) -> int:
        if n == 0:
            return 0
        
        return n % 10 + self.sum_of_digits(n // 10)


if __name__ == "__main__":
    n = 4576
   
    solution = Solution()
    result = solution.sum_of_digits(n)
    print(result) 