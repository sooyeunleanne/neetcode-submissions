class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)
        
        nums_sort = list(sorted(set(nums)))
        max_len = 1
        
        curr = 1
        for i in range(len(nums_sort)):
            if nums_sort[i - 1] + 1 == nums_sort[i]:
                curr += 1
            else:
                max_len = max(curr, max_len)
                curr = 1
            
        return max(max_len, curr)