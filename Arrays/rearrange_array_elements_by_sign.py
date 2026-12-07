class Solution:
    def rearrange_array_elements_by_sign(self, nums: list[int])->list[int]:
        n=len(nums)
        ans: list[int] = [0]*n
        posIndex=0
        negIndex=1

        for num in nums:
            if num <0:
                ans[negIndex]=num
                negIndex+=2
            else:
                ans[posIndex]=num
                posIndex+=2

        return ans

    def rearrange_array_elements_by_sign_II(self, nums: list[int])->list[int]:
        n=len(nums)
        pos: list[int] = []
        neg: list[int] = []

        for num in nums:
            if num > 0:
                pos.append(num)
            else:
                neg.append(num)

        if len(pos) > len(neg):
            for i in range(len(neg)):
                nums[2*i]=pos[i]
                nums[2*i+1]=neg[i]
            index=2*len(neg)
            for i in range(len(neg), len(pos), +1):
                nums[index]=pos[i]
                index+=1
        else:
            for i in range(len(pos)):
                nums[2*i]=pos[i]
                nums[2*i+1]=neg[i]
            index=2*len(pos)
            for i in range(len(pos), len(neg), +1):
                nums[index]=neg[i]
                index+=1

        return nums

def main() -> None:
    nums=[3,1,-2,-5,2,-4, 8,-9, -3]

    sol=Solution()

    ans = sol.rearrange_array_elements_by_sign_II(nums)
    print(ans)
 
if __name__ == "__main__":
    main()