class Solution:
    def arraySum(self, nums):
        #your code goes here
        return self._helper_(nums, 0, 0 )

    
    def _helper_(self, nums: list[int], i: int, sum: int)->int:

        if i == len(nums):
            return sum
        
        return self._helper_(nums, i+1, sum+nums[i])

if __name__ == "__main__":
    arr = [11, 2, 3, 4, 10]
 
    solution = Solution()
    result = solution.arraySum(arr)
    print(result)