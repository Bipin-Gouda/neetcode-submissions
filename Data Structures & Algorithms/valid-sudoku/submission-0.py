class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            rowhash={}
            for j in range(len(board[0])):
                if board[i][j] == '.':
                    continue
                elif board[i][j] in rowhash:
                    return False
                rowhash[board[i][j]] = 1
        
        for i in range(len(board[0])):
            colhash={}
            for j in range(len(board)):
                if board[j][i] == '.':
                    continue
                elif board[j][i] in colhash:
                    return False
                colhash[board[j][i]] = 1 

        for row in range(0, 9, 3):
            for col in range(0, 9, 3):
                squarehash = {}
                for i in range(row, row + 3):
                    for j in range(col, col + 3):
                        if board[i][j] == '.':
                            continue
                        if board[i][j] in squarehash:
                            return False
                        else:
                            squarehash[board[i][j]]=1

        return True


                
                
                
                