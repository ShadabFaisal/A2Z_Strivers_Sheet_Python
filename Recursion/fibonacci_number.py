class Solution:
    def find_nth_fibonacci_number(self, n: int) -> int:
        if n <= 1:
            return n

        return self.find_nth_fibonacci_number(n-1) + self.find_nth_fibonacci_number(n-2)


if __name__ == "__main__":
    n = 10
    # 0 1 1 2 3 5 8 13 21 34 55
    solution = Solution()
    result = solution.find_nth_fibonacci_number(n) 
    print(result)