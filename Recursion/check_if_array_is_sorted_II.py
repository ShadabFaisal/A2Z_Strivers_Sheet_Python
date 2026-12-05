class Solution:
    def check_if_array_is_sorted(self, nums: list[int]) -> bool:
        def is_sorted_from(index: int) -> bool:
            if index >= len(nums) - 1:
                return True
            if nums[index] > nums[index + 1]:
                return False
            return is_sorted_from(index + 1)

        return is_sorted_from(0)


if __name__ == "__main__":
    arr = [31, 22, 33, 43, 103]
 
    solution = Solution()
    print("Is the array sorted?:", solution.check_if_array_is_sorted(arr))

