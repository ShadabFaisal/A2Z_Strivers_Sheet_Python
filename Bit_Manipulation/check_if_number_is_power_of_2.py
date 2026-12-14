class Solution:
    def check_if_number_is_power_of_2(self, N: int) -> bool:
        return (N & (N-1)==0)
        
def main()-> None:
    N=64

    sol=Solution()
    is_power_of_2=sol.check_if_number_is_power_of_2(N)

    print(f'Number {N} is power of 2: {is_power_of_2}')

if __name__=='__main__':
    main()