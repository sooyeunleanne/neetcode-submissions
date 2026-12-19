class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        dr, dc = [-1, 0, 0, 1], [0, -1, 1, 0]
        used = [[False] * COLS for _ in range(ROWS)] 
        
        def dfs(r, c, i):
            if i == len(word):
                return True
            if (r < 0 or r >= ROWS or c < 0 or c >= COLS
                    or used[r][c] or board[r][c] != word[i]):
                return False
            
            used[r][c] = True
            for k in range(4):
                if dfs(r + dr[k], c + dc[k], i + 1):
                    return True   # note: used[r][c] stays True, fine since we return True all the way up
            used[r][c] = False
            return False
            
            return dfs(r + dr, c + dc, i + 1)
        
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True
        
        return False

