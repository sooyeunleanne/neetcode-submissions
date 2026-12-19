class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, curr = [], []
        used = [False] * len(nums)

        def bt():
            if len(curr) == len(nums):
                res.append(curr.copy())
                return
            
            for j in range(len(nums)):
                if used[j]:
                    continue
                
                curr.append(nums[j])
                used[j] = True
                bt()

                curr.pop()
                used[j] = False
        
        bt()
        return res