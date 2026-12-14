class Solution:
    def minimum_bit_flips_to_convert(self, start: int, goal: int) -> int:
        different_bits=start^goal
        flips=0
        # Scan all bits including leading zeros
        for _ in range(32):
            flips+=different_bits&1
            different_bits>>=1

        return flips
        
def main()-> None:
    start=10
    goal=7

    sol=Solution()
    ans=sol.minimum_bit_flips_to_convert(start, goal)

    print(f'Minimum bit flips required to get {goal} = {ans}')

if __name__=='__main__':
    main()