class Solution:
    def findFirstOccurence(self, arr: list[int], n: int, x:int):
        low=0
        high=n-1
        first=-1

        while low<=high:
            mid= low +(high-low) // 2
            if arr[mid]==x:
                first=mid
                high=mid-1
            elif arr[mid]<x:
                low=mid+1
            else:
                high=mid-1

        return first

    def findLastOccurence(self, arr: list[int], n: int, x:int):
        low=0
        high=n-1
        last=-1
    
        while low<=high:
            mid= low +(high-low) // 2
            if arr[mid]==x:
                last=mid
                low=mid+1   
            elif arr[mid]<x:
                low=mid+1
            else:  
                high=mid-1
    
        return last


# Driver code starts
def main() -> None:
    arr: List[int] = [1, 2, 4, 4, 4, 6, 8]
    target: int = 4
 
    obj = Solution()
    first=obj.findFirstOccurence(arr, len(arr), target)
    last=obj.findLastOccurence(arr, len(arr), target)
    print(f"The first and last Occurence of {target} is at index {first} and index {last}")
 
if __name__ == "__main__":
    main()