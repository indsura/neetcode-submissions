class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mymap = {}
        for i in nums:
            if i in mymap:
                return True
            else:
                mymap[i] = 1
        
        return False
        
        