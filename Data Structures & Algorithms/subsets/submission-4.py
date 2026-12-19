class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        curr = []

        def bt(i):
            if i >= len(nums):
                res.append(curr.copy())
                return
            
            # include nums[i]
            curr.append(nums[i])
            bt(i + 1)        # i+1, not i (otherwise infinite recursion)

            # don't include nums[i]
            curr.pop()
            bt(i + 1)
        
        bt(0)
        
        return res
