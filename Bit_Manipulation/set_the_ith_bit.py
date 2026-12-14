class Solution:
    def set_ith_bit(self, N: int, i: int) -> int:
        return (N | (1<<i))
        
def main()-> None:
    N=14
    i=0

    sol=Solution()
    ans=sol.set_ith_bit(N, i)

    print(f'Answer after setting ith bit is: {ans}')

if __name__=='__main__':
    main()