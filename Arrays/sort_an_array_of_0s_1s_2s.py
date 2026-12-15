class Solution:
    # Dutch National Flag Algorithm
    def sortColors(self, nums: list[int]):
        low=0
        mid=0
        high=len(nums)-1

        while mid<=high:
            if nums[mid]==0:
                nums[low], nums[mid]=nums[mid],nums[low]
                low+=1
                mid+=1
            elif nums[mid]==1:
                mid+=1
            else:
                nums[mid], nums[high]=nums[high],nums[mid]
                high-=1

# Driver code
def main() -> None:
    nums: list[int] = [2, 0, 2, 1, 0, 1, 0]
 
    # instance for class Solution
    sol: Solution = Solution()
 
    sol.sortColors(nums)
    print(nums)
 
 
if __name__ == "__main__":
    main()
