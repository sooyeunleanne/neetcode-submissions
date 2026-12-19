class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        curr = []

        def bt(i, curr_sum):
            if curr_sum == target:
                res.append(curr.copy())
                return
            if i >= len(candidates) or curr_sum > target:
                return
            
            curr.append(candidates[i])
            bt(i + 1, curr_sum + candidates[i])

            # skip candidates[i]: also skip all its duplicates
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            
            curr.pop()
            bt(i + 1, curr_sum)
        
        bt(0, 0)

        return res