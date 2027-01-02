class Solution(object):
    def issafe1(self,row,col,board,n):
        duprow = row 
        dupcol = col

        while row >= 0 and col >= 0:
            if board[row][col] == "Q":
                return False
            row -= 1
            col -= 1

        row = duprow
        col = dupcol

        while col >= 0:
            if board[row][col] == "Q":
                return False
            col -= 1

        row = duprow
        col = dupcol
        while row < n  and col >= 0:
            if board[row][col] == "Q":
                return False
            row += 1
            col -= 1

        return True

    def slove(self,col,board,res,n):
        if col == n:
            res.append(["".join(row) for row in board])
            return
        for row in range(n):
            if self.issafe1(row,col,board,n):
                board[row][col] = "Q"
                self.slove(col+1,board,res,n)
                board[row][col] = "."
    def solveNQueens(self, n):
        res = []
        board = []
        for i in range(n):
            board.append(["."]*n)
        self.slove(0,board,res,n)
        return res