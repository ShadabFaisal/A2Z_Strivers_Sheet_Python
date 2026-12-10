class Solution:
    def find_x_in_rotated_sorted_array(self, arr: list[int], n: int, x: int)->int:
        low=0
        high=n-1

        while low<=high:
            mid=low+(high-low)//2
            if arr[mid]==x:
                return mid

            #Left half is sorted
            if arr[low]<=arr[mid]:
                if arr[low]<=x and x<=arr[mid]:
                    high=mid-1
                else:
                    low=mid+1
            #Right half sorted
            else:
                if arr[mid]<=x and x<arr[high]:
                    low=mid+1
                else:
                    high=mid-1

        return -1

# Driver code starts
def main() -> None:
    arr: List[int] = [4, 5, 6, 7, 0, 1, 2]
    target: int = 0
 
    obj = Solution()
    index=obj.find_x_in_rotated_sorted_array(arr, len(arr),target)
    print(f"{target} is found at index {index}")
 
 
if __name__ == "__main__":
    main()