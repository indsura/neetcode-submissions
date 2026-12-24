class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        differenceS = {}
        for i in range(len(nums)):
            differenceS[target-nums[i]]=i

        for i in range(len(nums)):
            if nums[i] in differenceS.keys():
                if i!=differenceS[nums[i]]:
                    return [i, differenceS[nums[i]]]
        

        # {4:0,3:1,2:2,1:3}
        # [3,4,5,6]

        # diffList =list()
        # for i in nums:
        #     diffList.append(target - i)
        # for i in 