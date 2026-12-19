class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        freq = {}
        result = []
        for i in range(0,len(nums)):
            temp = target - nums[i]
            if temp in freq:
               result.append(freq[temp])
               result.append(i)
            freq[nums[i]] = i
        
        return result
        