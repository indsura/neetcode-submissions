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
        