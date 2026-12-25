class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        hashMap ={}
        
        for i in range(len(nums)):
            if nums[i] not in hashMap:
                hashMap[nums[i]] = i
            else:
                if abs(hashMap[nums[i]] - i)<=k:
                    return True
                hashMap[nums[i]] = i
        return False
        # for x in hashMap:
        # closest = 0
        # nums.sort()
        # if len(nums) < k :
        #     return len(set(nums))!=len(nums)

        
        # j = 0
        # new = len(nums) - k + 1
        # for i in range(new):
        #     if nums[i]==nums[k-1] and i!=k-1 and abs(i-j)<k:
        #         return True
                



        
            

