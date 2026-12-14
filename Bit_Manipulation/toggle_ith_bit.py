class Solution:
    def toggle_ith_bit(self, N: int, i: int) -> int:
        return (N ^ (1<<i))
        
def main()-> None:
    N=9
    i=2

    sol=Solution()
    ans=sol.toggle_ith_bit(N, i)

    print(f'Answer after toggle ith bit is: {ans}')

if __name__=='__main__':
    main()