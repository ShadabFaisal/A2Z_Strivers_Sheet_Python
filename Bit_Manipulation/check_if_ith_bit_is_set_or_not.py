class Solution:
    def check_if_ith_bit_set_using_left_shift(self, N: int, i: int) -> bool:
        if (N & (1<<i)) !=0:
            return True
        else:
            return False

    def check_if_ith_bit_set_using_right_shift(self, N: int, i: int) -> bool:
        if ((N>>i) & 1) ==1:
            return True
        else:
            return False

def main()-> None:
    N=14
    i=4

    sol=Solution()
    is_set=sol.check_if_ith_bit_set_using_right_shift(N, i)

    print(f'ith bit is set: {is_set}')

if __name__=='__main__':
    main()