class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        temp = set()
        for a in nums:
            if a in temp:
                return True
            else :
                 temp.add(a)
        return False