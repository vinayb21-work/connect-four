# Connect four
- Connect Four is a two-player connection game where the players take turns placing their pieces in a 7x6 grid.
- The first player to connect four of their pieces in a row, column, or diagonal wins.

## Entities
- Board
    - id
    - configuration (7*6)
- Player
    - id 
    - name
    - color
- Game
    - id
    - board
    - winner (fk - player.id)
    - state: completed | in-progress


## Methods:
- Board
    - printBoard()
    - hasFinished()
    - addPiece()

- Player
    - getName()
    - getColor()

- Game
    - start()