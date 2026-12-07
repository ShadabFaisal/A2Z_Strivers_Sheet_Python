class Solution:
    def leaders_in_array(self, nums: list[int])-> list[int]:
        n= len(nums)
        max_from_right=nums[n-1]

        leaders=[]
        leaders.append(nums[n-1])
        for i in range(n-2, -1, -1):
            if nums[i]>=max_from_right:
                leaders.append(nums[i])

            max_from_right=max(nums[i], max_from_right)

        leaders.reverse()

        return leaders

if __name__ == "__main__":
    nums = [10, 22, 12, 3, 0, 6]
 
    solution = Solution()
    leaders = solution.leaders_in_array(nums)
    print(leaders)