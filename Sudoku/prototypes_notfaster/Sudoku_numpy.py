import time
import numpy as np


def mean(l: list):
    return sum(l) / len(l)
# maybe use np.int8 instead of int python

# 12.45.7.9
def shrink(l):
    #n = [str(i) if i in l else "." for i in range(1,10) ]
    n = [str(num) if boolean else "." for num, boolean in enumerate(l, 1)]
    #print(n)
    return ''.join(n)


def new_board():
    return np.ones((9, 9, 9), dtype=int)


#[1,2,3][4,5,6][7,8,9]
#Help figure out which square you are in
def bound(num):
    a = 3*(num//3)
    return (a,a+3)



def print_option(j):
    if sum(j) == 1:
        print(f"[{np.argmax(j) + 1}]", end=' ')
    else:
        print("[.]", end=' ')


find_empty_count = 0
clear_count = 0
t = 0
timing = {"clone":[], "insert":[], "scan":[], "find":[]}

class Board:
    def __init__(self, board: np.ndarray[int], size: int, not_checked: list):
        # Rows
        self.board = board              
        # Cols            
        self.transp = self.board.transpose(1, 0, 2)
        self.size = size
        self.not_checked = not_checked

    # Prints board with all possibilities in string format
    def print_board_smol(self):
        for i in self.board:
            string = [shrink(j) for j in i]
            print(string)
            print()
        print()
  
    #Print board as if it was a real sudoku board
    def print_board_clean(self):
        for i in self.board:
            for j in i:
                print_option(j)
            print()
        print()


    def print_board_thirds(self):
            line = '-'*13
            print(f"|{line}|{line}|{line}|")
            for index_row,i in enumerate(self.board,1):
                for index_col,j in enumerate(i,1):
                    if index_col == 1:
                        print("|", end=' ')
    
                    print_option(j)
                    if not index_col%3:
                        print("|", end=' ')
                print()
                if not index_row%3:
                    print(f"|{line}|{line}|{line}|")
            print()

    #Clones board without changing original
    def deep_clone(self):
        return Board(self.board.copy(), self.size, self.not_checked.copy())
  
    # Sets square to 1 number, Adjust self.size, automatically calls clear_all()
    def insert(self,num: int, x: int, y: int):
        self.size -= sum(self.board[x][y])-1
        self.board[x][y].fill(0)
        self.board[x][y][num-1] = 1
        self.clear_all(num,x,y)

    # Clears row, column, and square of a coordinate of num 
    # returns False if clearing creates a duplicate/contradiction
    # returns True if successful
    def clear_all(self,num,x,y):
        self.not_checked.remove((x,y))
        #row =    [self.board[x][i] for i in range(9)]
        #col =    [self.board[i][y] for i in range(9)]
        # box = [self.board[i][j] 
        #           for i in range(*bound(x))
        #           for j in range(*bound(y)) 
        #           ]

        row = self.board[x]
        col = self.transp[y]

        box_view = self.board[slice(*bound(x)), slice(*bound(y))]
        box = np.empty(9, dtype=object)
        box[:] = [box_view[i, j] for i in range(3) for j in range(3)]
        # box = np.fromiter((box_view[i, j] for i in range(3) for j in range(3)), dtype=object, count=9)
        

        for seq_type in (row,col,box):
            save = set()
            """
            seq = seq_type[, num-1]
            self.size -= sum(seq)
            seq.fill(0)

            singles = seq[sum(seq) == 1]
            singletons = np.argmax(singles) + 1 ?
            if len(singletons) != len(set(singletons)):
                return False
            """

            print(seq_type)
            # print()
            # seq = seq_type[:, num-1]
            # print(seq)
            input()
            for square in seq_type:
                global clear_count; clear_count+= 1
                if sum(square) == 1:
                    singleton = np.argmax(square) + 1
                    if singleton in save:
                        return False                        #If duplicate found, raise error     
                    else:
                        save.add(singleton)                 #Otherwise save to be checked and skip remove
            
                elif square[num-1]:                            #if still an option
                    #seq.remove(num)
                    square[num-1] = 0
                    self.size -= 1
        
        return True
  
    # Clears the board until no more changes can be made
    # returns False if board is still not solved
    # returns True if board is solved
    # returns None if clearing resulted in error/contradiction
    def scan(self):
        while True:
            prev = self.size                                       #Save previous size
            for i,j in list(self.not_checked):
                if sum(self.board[i][j]) == 1:
                    singleton = np.argmax(self.board[i][j]) + 1
                    if not self.clear_all(singleton,i,j):       #If produced error, raise unsolvable to Multiscan()
                        return None
            new = self.size
            if new == prev: return False                           #If size doesn't change, return unsolved
            if new == 81: return True                              #If board is full, flag as solved
            #else scan again   

    # Recursively tries all combinations of given board and addes them to solutions
    def multiscan(self, solution):
        start = time.perf_counter()
        if len(self.not_checked) < 1:
            return
        i,j = self.not_checked[0]
        end = time.perf_counter()
        timing["find"].append(end-start)
        global multi_count; multi_count += sum(self.board[i][j])
        #print(self.board[i][j])
        for value, valid in enumerate(self.board[i][j],1):                #Assert that each option is correct/valid
            if valid:
                start = time.perf_counter()
                b = self.deep_clone()
                end = time.perf_counter()
                timing["clone"].append(end-start)
    
                start = time.perf_counter()
                b.insert(value,i,j) 
                end = time.perf_counter()
                timing["insert"].append(end-start)
                
    
                start = time.perf_counter()
                solved = b.scan()
                end = time.perf_counter()
                timing["scan"].append(end-start)
                if solved is None:                      #If board produced error, skip the option
                    continue                              
                elif not solved:                        #Recursively move to the next square and transfer new checked list
                    b.next_empty = i
                    b.multiscan(solution)                         
                else:                                   #Save if solved  
                    #print("solulu")
                    solution.append(b.board)             
        
    # Calls multiscan() and returns list of all solutions
    def all_solutions(self):
        solutions = []
        self.multiscan(solutions)
        return solutions

# start = time.perf_counter()
# end = time.perf_counter()
# print(end-start)

#Take input and clear new inputs
'''
script = [
          '4,1', '5,2',
          'D', '7,5', '6,7', 
          'D', '2,8', '8,9', 
          'D', '9,4', '5,5', 
          'D', '8,2', '6,3',
          'D', '2,2', '6,4',
          'D', '4,7', '7,8', '6,9',
          'D', '7,2', '4,5', '5,6', 
          'D', '8,3', '9,6', 
          'D'
        ]

script = [
          '8,1', '2,2', '6,4', '1,9',
          'D', '8,6', 
          'D', '2,5', '9,6', 
          'D', '7,1', '6,3', '4,6', '1,8', 
          'D', '9,1', '4,3', '3,5', '8,8',
          'D', '3,3', '5,7',
          'D', '2,3', '3,4', '9,5', '5,6', '6,9',
          'D', '9,2', '8,4', '1,7', 
          'D', '2,4', '7,6', '9,8',
          'D'
        ]

print()
row = 1
while 0 < row < 10:
  for coord in script:
    if coord in ("u","U"):
      row -= 1
    elif coord in ("d","D"):
      row += 1
    else:
      num, col = int(coord[0]), int(coord[2])
      print(row-1,col-1,num)
      original.insert(num, row-1, col-1)
  break
  

# Michelle
start_board = [
  [8, 2, x, 6, x, x, x, x, 1], 
  [x, x, x, x, x, 8, x, x, x], 
  [x, x, x, x, 2, 9, x, x, x], 
  [7, x, 6, x, x, 4, x, 1, x], 
  [9, x, 4, x, 3, x, x, 8, x], 
  [x, x, 3, x, x, x, 5, x, x], 
  [x, x, 2, 3, 9, 5, x, x, 6], 
  [x, 9, x, 8, x, x, 1, x, x], 
  [x, x, x, 2, x, 7, x, 9, x]
]

'''
# '4,1','5,2','D', '2,3', '7,5', '6,7', 'D', '2,8', '8,9', 'D', '9,4', '5,5', 'D', '8,2', '6,3', '2,7', 'D', '2,2', '6,4', '7,7', '5,8', 'D', '4,7', '7,8', '6,9', 'D', '7,2', '4,5', '5,6', 'D', '8,3', '9,6', 'D']

'''
a = [
  [x, x, x, x, x, x, x, x, x], 
  [x, x, x, x, x, x, x, x, x], 
  [x, x, x, x, x, x, x, x, x], 
  [x, x, x, x, x, x, x, x, x], 
  [x, x, x, x, x, x, x, x, x], 
  [x, x, x, x, x, x, x, x, x], 
  [x, x, x, x, x, x, x, x, x], 
  [x, x, x, x, x, x, x, x, x], 
  [x, x, x, x, x, x, x, x, x]
]

start_board = [
  [4, 5, x, x, x, x, x, x, x], 
  [x, x, x, x, 7, x, 6, x, x], 
  [x, x, x, x, x, x, x, 2, 8], 
  [x, x, x, 9, 5, x, x, x, x], 
  [x, 8, 6, x, x, x, x, x, x], 
  [x, 2, x, 6, x, x, x, x, x], 
  [x, x, x, x, x, x, 4, 7, 6], 
  [x, 7, x, x, 4, 5, x, x, x], 
  [x, x, 8, x, x, 9, x, x, x]
]
'''

x = 'x'

start_board = [
  [4, 5, 1, x, x, x, x, x, x], 
  [x, x, x, x, 7, x, 6, x, x], 
  [x, x, x, x, x, x, x, 2, 8], 
  [x, x, x, 9, 5, x, x, x, x], 
  [x, 8, 6, x, x, x, x, x, x], 
  [x, 2, x, 6, x, x, x, x, x], 
  [x, x, x, x, x, x, 4, 7, 6], 
  [x, 7, x, x, 4, x, x, 1, x], 
  [x, x, 8, x, x, 9, x, x, x]
]
coordinates = [(i,j) for i in range(9) for j in range(9)]
original = Board(new_board(), 9**3, coordinates)  #New board

for row, listt in enumerate(start_board):
    for col, num in enumerate(listt):
        if num != x:
            original.insert(num,row,col)



#print(precheck)
print("Original Board")
original.print_board_clean()
#original.print_board_smol()
print()
#original.print_board()


  
multi_count = 0
solutions = []
#9,489,072 (col,row,square)
#9,528,410 (row,col,square)

test = True
if test:
    times = 1
    total_time = 0
    for i in range(times):
        start = time.perf_counter()
        solulu = original.all_solutions()
        duration = time.perf_counter()-start

        total_time += duration
        print(f"\n{len(solulu)} Solutions")
        print(f"Runtime: {duration//60} min {duration%60:.3} s\n")
        print(f"~ {multi_count/duration:.7} boards checked per second")
        print(f"~ {multi_count} boards checked total")
        print(f"Find empty checks {find_empty_count:,}")
        print(f"Clear checks {clear_count:,}")
        print("\n\n\n")
        #original.print_board_thirds()
    avg_time = total_time/times
    print(f"Average Runtime: {avg_time//60} min {avg_time%60:.3} s\n")

for funcs, timings in timing.items():
    print(f"{funcs}: {mean(timings)}")
'''
for board in solulu:
  print_board_clean(board)
'''



