class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ## constructing dictionary
        numsDict = {}
        
        for i,x in enumerate(nums):
            diff = target - x
            
            #print(numsDict, numsDict.get(diff))
            if(numsDict.get(diff) is not None and i!=numsDict.get(diff)):
                #print(i,x)
                sortedList = list([i,numsDict.get(diff)])
                sortedList.sort()
                return sortedList
            else:
                numsDict[x] = i
            
                
