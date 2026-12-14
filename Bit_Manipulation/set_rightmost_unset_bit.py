class Solution:
    def set_the_right_most_unset_bit(self, N: int) -> int:
        return N | (N + 1)
        
def main()-> None:
    N=13

    sol=Solution()
    ans=sol.set_the_right_most_unset_bit(N)

    print(f'Answer after setting rightmost unset bit is: {ans}')

if __name__=='__main__':
    main()