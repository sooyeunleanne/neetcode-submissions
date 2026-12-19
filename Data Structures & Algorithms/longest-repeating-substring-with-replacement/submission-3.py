class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        count = {}
        max_length = 0
        max_freq = 0

        for right in range(len(s)):
            if s[right] not in count:
                count[s[right]] = 0
            count[s[right]] += 1

            max_freq = count[s[right]] if max_freq < count[s[right]] else max_freq
            length = right - left + 1
            if (length - max_freq) > k:
                count[s[left]] -= 1
                left += 1
            else: 
                max_length = max(max_length, length)
            
        return max_length
