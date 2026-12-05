class Solution:

    def _reverse(self, s: str) -> str:
        if len(s) <= 1:
            return s

        return self._reverse(s[1:]) + s[0]

if __name__ == "__main__":
    s: str ='SHADAB'
 
    solution = Solution()

    result = solution._reverse(s.lower())
    print(result)