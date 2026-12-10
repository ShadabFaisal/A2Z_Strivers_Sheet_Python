
class Solution:
    def findPow_x_n(self, x: float, n:int):
        ans: float =1.0
        nn=n
        if nn<0:
            nn=-1*nn

        while nn>0:
            if nn%2==1:
                ans=ans*x
                nn-=1
            else:
                x=x*x
                nn/=2

        if n<0:
            ans= float(1.0)/float(ans)

        return ans
    
def main()->None:
    x=2.0
    n=10

    obj=Solution()
    ans=obj.findPow_x_n(x,n)
    print(ans)

if __name__=="__main__":
    main()