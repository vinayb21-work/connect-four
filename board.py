class Board:
    def __init__(self):
        self.board = [['' for _ in range(7)] for _ in range(6)]

    def printBoard(self):
        for row in self.board:
            print("   |    ".join(row))

    def addPiece(self, column, color):
        print("column", column)
        print("color", color)
        if self._isColumnFull(column):
            print("Column is full")
            return False
        for row in range(len(self.board) - 1, -1, -1):
            if self.board[row][column] == '':
                self.board[row][column] = 'R' if color == "red" else 'Y'
                return row
        return False

    def hasFinished(self, row, column, color):
        piece = 'R' if color == "red" else 'Y'
        for direction in ["horizontal", "vertical", "diagonal"]:
            if self._hasFinishedInDirection(row, column, direction, piece):
                return True
        return False

    def _hasFinishedInDirection(self, row, column, direction, piece):
        if direction == "horizontal":
            deltas = [(0, 1)]
        elif direction == "vertical":
            deltas = [(1, 0)]
        elif direction == "diagonal":
            deltas = [(1, 1), (1, -1)]
        else:
            return False

        for dr, dc in deltas:
            if self._countInLine(row, column, dr, dc, piece) >= 4:
                return True
        return False

    def _countInLine(self, row, column, dr, dc, piece):
        count = 1
        count += self._countConsecutive(row, column, dr, dc, piece)
        count += self._countConsecutive(row, column, -dr, -dc, piece)
        return count

    def _countConsecutive(self, row, column, dr, dc, piece):
        count = 0
        r, c = row + dr, column + dc
        while (
            0 <= r < len(self.board)
            and 0 <= c < len(self.board[0])
            and self.board[r][c] == piece
        ):
            count += 1
            r += dr
            c += dc
        return count

    def _isColumnFull(self, column):
        print("board", self.board)
        return self.board[0][column] != ''

