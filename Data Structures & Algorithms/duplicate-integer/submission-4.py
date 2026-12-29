class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        se = set()
        for n in nums:
            if n in se:
                return True
            se.add(n)
        
        return False