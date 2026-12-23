class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        from collections import defaultdict

        """check rows, check columns, check 3x3 boards
        correct way is to use a hashset to check each indivudally
        using hashset for rows, columns and 3x3 boards
        how the 3x3 works is that we will group areas of the grid such as
        rows 0,1,2 into 0

        ex:
        0   1    2
    0  3x3 3x3 3x3
    1. 3x3 3x3 3x3
    2. 3x3 3x3 3x3

        Lets say I wanted to check if there was a duplicate in [0,0] and specially I wanted to check square at index [0,2] if I were to divide the both by 3 [0//3 and 2//3] it would round down to 0,0 (This is how the 3x3 check works)
    
        """ 
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        #hard code the values since we know its a 9x9 board
        for r in range(9):
            for c in range(9):
                #skip empty spaces
                if board[r][c] == ".":
                    continue
                #check if current value already exists in the hashsets
                if (board[r][c] in rows[r] or
                    board[r][c] in cols[c] or
                    board[r][c] in squares[(r//3, c//3)]):
                    return False
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                squares[(r//3,c//3)].add(board[r][c])
        return True
            