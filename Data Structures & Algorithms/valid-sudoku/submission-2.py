class Solution:
    def isValidSet(self, s):
        filtered = [c for c in s if c != "."]
        return len(set(filtered)) ==  len(filtered)

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check the rows
        for row in board:
            if not self.isValidSet(row):
                return False

        # check the columns
        for col in range(9):
            curr_s = []
            for row in range(9):
                curr_s.append(board[row][col])
            if not self.isValidSet(curr_s):
                return False

        # check the squares
        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                sub_box = []
                for i in range(3):
                    for j in range(3):
                        sub_box.append(board[r + i][c + j])
                if not self.isValidSet(sub_box):
                    return False

        return True
            
