class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS, COLS = len(board), len(board[0])
        rows = {}
        cols = {}
        boxes = {}

        for r in range(ROWS):
            for c in range(COLS):
                b = (r // 3 * 3) + c // 3

                num = board[r][c]
                if num == ".":
                    continue

                if r not in rows:
                    rows[r] = []
                if c not in cols:
                    cols[c] = []
                if b not in boxes:
                    boxes[b] = []
                
                if num in rows[r] or num in cols[c] or num in boxes[b]: 
                    print(num in rows[r], num in cols[c], num in boxes[b])
                    return False 

                rows[r].append(num)
                cols[c].append(num)
                boxes[b].append(num) 

        return True             