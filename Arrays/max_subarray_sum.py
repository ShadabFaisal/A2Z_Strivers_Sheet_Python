class Solution:
    def max_subarray_sum(self, nums: list[int]) -> int:
        max_sum: int = float('-inf')
        sum: int = 0

        for num in nums:
            sum+=num
            max_sum = max(max_sum, sum)

            if sum<0:
                sum=0

        return max_sum

    
    def print_max_subarray_sum(self, nums: list[int]) -> list[int]:
        max_sum: int = float('-inf')
        sum: int = 0
        ans_start: int = -1
        ans_end: int = -1
    
        for i in range(len(nums)):
            if sum==0:
                start=i

            sum+=nums[i]

            if sum>max_sum:
                max_sum=sum
                ans_start=start
                ans_end=i
    
            if sum<0:
                sum=0
    
        for i in range(ans_start, ans_end+1):
                print(nums[i], end=" ")

if __name__ == "__main__":
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
 
    solution = Solution()
    print(solution.max_subarray_sum(nums))

    solution.print_max_subarray_sum(nums)