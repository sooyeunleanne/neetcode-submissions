class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        curr = []

        def is_palindrome(l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            
            return True
        
        def bt(i):
            if i >= len(s):
                res.append(curr.copy())
                return
            
            for j in range(i, len(s)):
                if is_palindrome(i, j):
                    curr.append(s[i:j+1])
                    bt(j+1)
                    curr.pop()

        bt(0)
        return res
                
