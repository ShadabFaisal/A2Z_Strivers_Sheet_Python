class Solution:
    def count_set_bits(self, N: int) -> int:
        cnt=0
        while N>1:
            cnt+=(N & 1)
            N=N>>1

        if N==1:
            cnt+=1

        return cnt

    def count_set_bits_2(self, N:int)-> int:
        cnt=0
        while N!=0:
            N=N&(N-1)
            cnt+=1

        return cnt
        
def main()-> None:
    N=13

    sol=Solution()
    count=sol.count_set_bits_2(N)

    print(f'Number of set bits in {N} is: {count}')

if __name__=='__main__':
    main()