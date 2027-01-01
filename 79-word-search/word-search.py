class Solution(object):
    def exist(self, board, word):
        n = len(board)
        m = len(board[0])
        def find(i,j,indx):
            if indx == len(word):
                return True
            if i< 0 or j<0 or i >= n or j >= m or board[i][j] == "@":
                return False
            if word[indx] != board[i][j]:
                return False
            temp = board[i][j]
            board[i][j] = "@"
            found = (
                find(i+1,j,indx+1,) or
                find(i-1,j,indx+1) or
                find(i,j+1,indx+1) or 
                find(i,j-1,indx+1)
            )
            board[i][j] = temp
            return found
        for i in range(n):
            for j in range(m):
                if board[i][j] == word[0] and find(i,j,0):
                    return True
        return False

