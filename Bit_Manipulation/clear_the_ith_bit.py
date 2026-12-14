class Solution:
    def clear_ith_bit(self, N: int, i: int) -> int:
        return (N & ~(1<<i))
        
def main()-> None:
    N=13
    i=2

    sol=Solution()
    ans=sol.clear_ith_bit(N, i)

    print(f'Answer after clear ith bit is: {ans}')

if __name__=='__main__':
    main()