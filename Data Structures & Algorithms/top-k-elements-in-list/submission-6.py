class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            if num not in count:
                count[num] = 0

            count[num] += 1
        
        count = [item[0] for item in sorted(count.items(), key = lambda x:x[1], reverse=True)[:k]]
        return count