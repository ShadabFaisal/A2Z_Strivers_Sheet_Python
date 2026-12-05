class Solution:
    def print_N_to_1_app1(self, i: int, n: int) -> None:
        if i > n:
            return
        self.print_N_to_1_app1(i + 1, n)
        print(i)

    def print_N_to_1_app2(self, i: int, n: int) -> None:
        if i < 1:
            return
        print(i)  
        self.print_N_to_1_app2(i - 1, n)
        

if __name__ == "__main__":
    n = 5
 
    solution = Solution()
    solution.print_N_to_1_app1(1, n)
    print('------------------------------------')
    solution.print_N_to_1_app2(n, n)