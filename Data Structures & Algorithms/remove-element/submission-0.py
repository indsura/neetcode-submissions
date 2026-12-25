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

        # j = 3 ; i = 0 ; final = 2
        # j = 2 ; i = 0 ; final = 2 [2,2,2,3]
        # j = 1 ; i = 1 ; final = 1 
        # j = 1 ; i = 2 ; final = 1 
        # j = 1 ; i = 3 ; final = 1 [2,2,2,2]
        # j = 0 ; i = 4 ; final = 0

