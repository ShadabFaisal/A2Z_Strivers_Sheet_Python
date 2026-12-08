class Solution:
    def count_subarrays_with_xor(self, nums: list[int], k: int):
        prefix_count={0:1}

        prefix_xor=0
        count=0

        for num in nums:
            prefix_xor^=num
            needed_xor=prefix_xor^k

            count+= prefix_count.get(needed_xor,0)
            prefix_count[prefix_xor]=(prefix_count.get(prefix_xor, 0)+1)

        return count



def main() -> None:
    nums=[4,2,2,6,4]
    k=6
    sol=Solution()
    count=sol.count_subarrays_with_xor(nums,k)
    print(f'There are {count} subarrays with xor {k}')
 
if __name__ == "__main__":
    main()