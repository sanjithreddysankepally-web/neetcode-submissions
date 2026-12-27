class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        d = {}

        for i,n in enumerate(nums):
            d[n] = i
        
        for j in range(len(nums)):
            if target - nums[j] in d:
                if d[target - nums[j]] != j:
                    return [j , d[target - nums[j]]]


        