class Solution:
    def longestConsecutiveSequence(self, nums: list[int])->int:
        values=set(nums)
        longest_length=0

        for value in values:
            if value-1 in values:
                continue

            curr_length=1
            next_value=value+1

            while next_value in values:
                curr_length+=1
                next_value+=1

            longest_length=max(longest_length,curr_length)

        return longest_length

def main() -> None:
    nums=[3,1,-2,-5,2,-4, 8,-9, -3]

    sol=Solution()

    length=sol.longestConsecutiveSequence(nums)
    print(f"The length of the Longest Consecutive Sequence is: {length}")
 
if __name__ == "__main__":
    main()