class Solution:
    def factorial_of_number(self,n: int) -> int:
        if n == 0:
            return 1

        return n * self.factorial_of_number(n-1)

if __name__ == "__main__":
    n = 4
 
    solution = Solution()
    result = solution.factorial_of_number(n)
    print(result)