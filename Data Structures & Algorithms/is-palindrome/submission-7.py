class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()

        s_alnum = ""
        for c in s:
            if c.isalnum():
                s_alnum += c
        
        print(s_alnum)

        right = len(s_alnum) - 1
        for left in range(len(s_alnum)//2):
            if s_alnum[left] != s_alnum[right]:
                return False
            
            right -= 1
        
        return True
