class Solution:
    def reverse_an_array(self, arr: list[int]) -> None:
        self._reverse_helper(arr, 0, len(arr) - 1)

    def _reverse_helper(self, arr: list[int], start: int, end: int) -> None:
        if start >= end:
            return

        arr[start], arr[end] = arr[end], arr[start]
        self._reverse_helper(arr, start + 1, end - 1)

    def _reverse(self, arr: list[int], i: int, n: int) -> None:
        if i >= n/2:
            return

        arr[i], arr[n-i-1] = arr[n-i-1], arr[i]
        self._reverse(arr, i + 1, n)


if __name__ == "__main__":
    arr = [1, 2, 3, 4, 10]
 
    solution = Solution()
    solution.reverse_an_array(arr)
    print(arr)
    solution._reverse(arr, 0, len(arr))
    print(arr)