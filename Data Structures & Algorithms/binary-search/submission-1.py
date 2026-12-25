import math
class Solution:
    def search(self, nums: List[int], target: int) -> int:
       
        l = 0
        r = len(nums)-1
        mid = math.ceil((r + l) / 2)
        while l < mid and mid < r:
            
            if nums[mid] < target:
                l = mid 
            elif nums[mid] > target:
                r = mid
            elif nums[mid] == target:
                return mid
            else:
                break
            mid = math.ceil((r + l) / 2)
        
        if nums[l] == target:
            return l
        elif nums[r] ==target:
            return r
        else:
            return -1
