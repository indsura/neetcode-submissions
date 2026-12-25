class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        for x in nums:
            if x != val:
                k+=1
        final = k
        index = 0
        j = len(nums) - 1
        i = 0
        while i < len(nums):
            if final == 0:
                break
            elif j>=0 and nums[j]==val:
                j-=1
            elif j>=0 and nums[i]==val:
                nums[i]=nums[j]
                j-=1
                final-=1
                i+=1
            elif nums[i]!=val and nums[j]!=val:
                i+=1
            
            
        
        return k



