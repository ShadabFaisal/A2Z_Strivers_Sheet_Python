class Solution:
    def print_name_n_times(self, name: str, n: int) -> None:
        if n == 0:
            return
        print(name)
        self.print_name_n_times(name, n - 1)
        

if __name__ == "__main__":
    n = 5
 
    solution = Solution()
    solution.print_name_n_times("John", n)