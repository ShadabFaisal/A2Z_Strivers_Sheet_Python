class Solution:
    def print_1_to_N_app1(self, i: int, n: int) -> None:
        if i > n:
            return
        print(i)
        self.print_1_to_N_app1(i + 1, n)

    def print_1_to_N_app2(self, i: int, n: int) -> None:
        if i < 1:
            return
        self.print_1_to_N_app2(i - 1, n)
        print(i)
        

if __name__ == "__main__":
    n = 5
 
    solution = Solution()
    solution.print_1_to_N_app1(1, n)
    print('------------------------------------')
    solution.print_1_to_N_app2(n, n)