from board import Board
from player import Player

class Game:
    def __init__(self):
        print("Game initialized")
        print("Enter player 1 name:")
        player1Nname = input()
        print("Enter player 2 name:")
        player2Name = input()
        self.player1 = Player(player1Nname, "red")
        self.player2 = Player(player2Name, "yellow")
        print("Game started")
        print("Player 1: ", self.player1.name)
        print("Player 2: ", self.player2.name)
        print("Board:")
        self.board = Board()
        self.board.printBoard()
        self.state = "in-progress"
        self.winner = None

    def start(self):
        player1Turn = True
        while True:
            if player1Turn:
                print("Player 1: ", self.player1.name)
            else:
                print("Player 2: ", self.player2.name)
            player = self.player1 if player1Turn else self.player2
            print("Board:")
            self.board.printBoard()
            print("Enter column (1-7):")
            row = False
            while row is False:
                column = int(input()) - 1
                if column < 0 or column > 6:
                    print("Invalid column")
                    continue
                row = self.board.addPiece(column, player.color)
                if row is False:
                    print("Column is full")
            if self.board.hasFinished(row, column, player.color):
                print("Player ", player.name, " has won!")
                self.state = "completed"
                self.winner = player
                break
            player1Turn = not player1Turn
            print("Board:")
            self.board.printBoard()

game = Game()
game.start()