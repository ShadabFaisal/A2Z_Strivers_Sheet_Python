class Solution:
    def remove_the_right_most_set_bit(self, N: int) -> int:
        return (N & (N-1))
        
def main()-> None:
    N=84

    sol=Solution()
    ans=sol.remove_the_right_most_set_bit(N)

    print(f'Answer after clearing rightmost set bit is: {ans}')

if __name__=='__main__':
    main()