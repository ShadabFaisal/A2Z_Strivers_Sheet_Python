from typing import List
class Solution:
    def swap(self,a: int, b: int) -> List[int]:
        a=a^b
        b=a^b
        a=a^b

        return [a,b]

def main()-> None:

    a=5
    b=6

    sol=Solution()
    ans=sol.swap(a,b)

    print(f'Value of a is: {ans[0]} \nValue of b is: {ans[1]}')

if __name__=='__main__':
    main()