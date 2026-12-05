class Solution:

    def _check_if_palindrome(self, s: str, i: int, n: int) -> bool:
        if i >= n/2:
            return True

        if s[i] != s[n-i-1]:
            return False

        return self._check_if_palindrome(s, i + 1, n)

if __name__ == "__main__":
    name='MADAM'
 
    solution = Solution()

    result = solution._check_if_palindrome(name, 0, len(str(name)))
    print(result)