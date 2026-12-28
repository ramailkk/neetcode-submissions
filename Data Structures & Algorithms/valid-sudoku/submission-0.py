class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        seen_x = set()
        seen_y = set()


        for row in range(9):
            for col in range(9):
                cord_y = board[row][col]
                cord_x = board[col][row]
                if cord_y in seen_y:
                    return False
                if cord_x in seen_x:
                    return False
                if cord_y != '.':
                    seen_y.add(cord_y)
                if cord_x != '.':
                    seen_x.add(cord_x)
            seen_y.clear()
            seen_x.clear()

        seen = set()

        for row in range(3):
            for col in range(3):
                for x in range(3):
                    for y in range(3):
                        cord = board[row*3+x][col*3+y]
                        if cord in seen:
                            return False
                        if cord != '.':
                            seen.add(cord)
                seen.clear()
        return True



        