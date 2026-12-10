class Solution:
    def find_x_in_rotated_sorted_array(self, arr: list[int], n: int, x: int)->int:
        low=0
        high=n-1

        while low<=high:
            mid=low+(high-low)//2
            if arr[mid]==x:
                return mid

            if arr[low]==arr[mid] and arr[mid]==arr[high]:
                low+=1
                high-=1
                continue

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
    arr: List[int] = [1,3,3,3,3,3,3,3]
    target: int = 1
 
    obj = Solution()
    index=obj.find_x_in_rotated_sorted_array(arr, len(arr),target)
    if index!=-1:
        print(f"{target} is found at index {index}")
    else:
        print(f"{target} NOT FOUND!")
 
 
if __name__ == "__main__":
    main()