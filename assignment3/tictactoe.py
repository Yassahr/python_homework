import math

class TictactoeException(Exception):
    def __init__(self, message):
        self.message=message
        super().__init__()


class Board:
    valid_moves=["upper left", "upper center", "upper right", "middle left", "center", "middle right", "lower left", "lower center", "lower right"]
    def __init__(self):
        self.board_array= [['','',''], ['', '',''], ['', '','']]
        self.turn='X'
        self.turn_count=0
    def __str__(self):
        string_board=''
        for row in self.board_array:
            string_board+= '|'.join(row) + '\n'
    def move(self, move_string):
        try:
            if move_string not in Board.valid_moves:
                raise TictactoeException('That\'s not a valid move.')
            suggested_move_index= Board.valid_moves.index(move_string)

            coordinate_array_index=math.floor((suggested_move_index)/3)
            #gets decimal of index/3 then multiplies it 10 to make whole number then divide buy 3 to get index
            coordinate_element_index=((((suggested_move_index)/3)-coordinate_array_index)*10)/3

            if(self.board_array[coordinate_array_index][coordinate_element_index]!= ''):
                raise TictactoeException('That spot is taken')
            # reassigning turn value and adding move to board
            self.board_array[coordinate_array_index][coordinate_element_index]= self.turn

            #increase turn count
            self.turn_count+=1 
            if self.turn=='X':
                self.turn='O'
            else:
                self.turn='X'
        except TictactoeException as e:
            return e
    #last_move placeholder
    def whats_next(self):
        is_board_full= self.turn_count==9
        is_there_winner=0 
        results=''
        for row in self.board_array:
            if ''.join(row)== 'XXX':
                is_there_winner+=1
                results+="X has won"
            elif ''.join(row)== 'OOO':
                is_there_winner+=1
                results+="O has won"
            if is_board_full and bool(is_there_winner):
                results="Cat's Game"
        outcome_tuple=(is_there_winner, results)
        if is_there_winner!=True and is_board_full!= True:
            return f'{self.turn}\'s turn'
        else:
            return tuple
       
            

        

        
    @classmethod
    def get_valid_moves(cls):
        return Board.valid_moves



# if __name__ == "__main__":
#     board = Board()
#     print("Welcome to TicTacToe!")
#     print(board)
#     while True:
#         over, message = board.whats_next()
#         if over:
#             print(message)
#             break
#         print(message)
#         move = input("Enter your move: ")
#         try:
#             board.move(move)
#         except TictactoeException as e:
#             print("Error:", e.message)
#         print(board)
