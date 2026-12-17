class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        no_dupe = set(nums)
        return len(no_dupe) != len(nums)