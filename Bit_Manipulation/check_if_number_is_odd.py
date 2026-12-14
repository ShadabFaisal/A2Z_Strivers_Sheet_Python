class Solution:
    def check_if_odd(self, N: int) -> int:
        return (N&1==1)
        
def main()-> None:
    N=100

    sol=Solution()
    is_odd=sol.check_if_odd(N)

    print(f'Number {N} is Odd: {is_odd}')

if __name__=='__main__':
    main()