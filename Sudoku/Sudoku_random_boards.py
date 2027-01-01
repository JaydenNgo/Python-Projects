import time
import random

def verify_board(board):
    for row in board:
        if len(set(row)) != 9:
            return False
    for i in range(9):
        col = [board[j][i] for j in range(9)]
        if len(set(col)) != 9:
            return False
    for x in range(1,7,3):
        for y in range(1,7,3):
            square = [board[i][j] for j in range(*bound(y)) for i in range(*bound(x))]
            if len(set(square)) != 9:
                return False
    return True
    
# make it so all of the counts are class attributes instead of globals

# make multiscan return the list of solutions
def shrink(l):
    n = [str(i) if i in l else "." for i in range(1,10) ]
    #print(n)
    return ''.join(n)


def new_board():
    return [[list(range(1,10)) for _ in range(9)] for _ in range(9)]


# [1,2,3][4,5,6][7,8,9]
# Help figure out which third you are in
bounds = {
          0: (0,1,2),
          1: (0,1,2),
          2: (0,1,2),
          3: (3,4,5),
          4: (3,4,5),
          5: (3,4,5),
          6: (6,7,8),
          7: (6,7,8),
          8: (6,7,8),
          }

range9 = (0,1,2,3,4,5,6,7,8)

def bound(num):
    a = 3*(num//3)
    return (a,a+3)

def clone(board):
  return [[j.copy() for j in i] for i in board]

# if one option, print it, else [.]
def print_option(l):
    if len(l) == 1:
        print(l, end=' ')
    else:
        print("[.]", end=' ')



clear_count = 0
issues = 0
clear_all_count = 0

class Board:
    def __init__(self, board: list[list[list[int]]], size: int, not_checked: list[tuple]):
        self.board = board
        self.size = size
        self.not_checked = not_checked

    # Prints board with all possibilities in string format
    def print_board_smol(self):
        for i in self.board:
            string = [shrink(j) for j in i]
            print(string)
            print()
        print()
  
    # Print board as if it was a real sudoku board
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

    # Clones board without changing original
    def deep_clone(self):
        return Board(clone(self.board), self.size, self.not_checked.copy())
  
    # Sets square to 1 number, Adjust self.size, automatically calls clear_all()
    def insert(self,num,x,y):
        self.size -= len(self.board[x][y])-1
        self.board[x][y] = [num]
        self.clear_all(num,x,y)

    # Clears row, column, and square of a coordinate of num 
    # returns False if clearing creates a duplicate/contradiction
    # returns True if successful
    def clear_all(self,num,x,y):
        global clear_all_count; clear_all_count += 1
        row =    [self.board[x][i] for i in range9]
        col =    [self.board[i][y] for i in range9]
        square = [self.board[i][j] for i in bounds[x] for j in bounds[y]]

        self.not_checked.remove((x,y))

        #(row,col,square)
        for seq_type in (row,col,square):
            save = set()
            for seq in seq_type:
                if len(seq) == 1:
                    singleton = seq[0]
                    if singleton in save:
                        global issues; issues += 1
                        return False                        #If duplicate found, raise error     
                    else:
                        save.add(singleton)                 #Otherwise save to be checked and skip remove
            
                elif num in seq: 
                    seq.remove(num)
                    self.size -= 1
        
        return True
  
    # Clears the board until no more changes can be made
    # returns False if board is still not solved
    # returns True if board is solved
    # returns None if clearing resulted in error/contradiction
    def scan(self):
        while True:
            prev = self.size                                       #Save previous size
            for i,j in self.not_checked.copy():
                if len(self.board[i][j]) == 1:
                    if not self.clear_all(self.board[i][j][0],i,j):  #If produced error, raise unsolvable to Multiscan()
                        return None
            new = self.size
            if new == prev: return False                           #If size doesn't change, return unsolved
            if new == 81: return True                              #If board is full, flag as solved
            #else scan again

    # Recursively tries all combinations of given board and adds them to solutions
    def multiscan(self, solution):
        i,j = self.not_checked[0]
        global multi_count; multi_count += len(self.board[i][j])
        for k in self.board[i][j]:                #Assert that each option is correct/valid
            b = self.deep_clone()
            b.insert(k,i,j)
            solved = b.scan()
            if solved is None:                      #If board produced error, skip the option
                continue                              
            elif not solved:                        #Recursively move to the next square
                b.multiscan(solution)                         
            else:                                   #Save if solved  
                solution.append(b.board)
        
    # Calls multiscan() and returns list of all solutions
    def all_solutions(self):
        solutions = []
        self.multiscan(solutions)
        return solutions

def rand8():
    return random.randint(0,8)

#Take input and clear new inputs

def get_nums(nines):
    """returns list of all numbers in a given list"""
    return [i for i in nines if isinstance(i, int)]

def preverify(board):
    """
    Checks if given board is seems feasible \n
    returns bool of whether the board is or isnt
    """
    
    for row in board:
        rrow = get_nums(row)
        #print(rrow)
        if len(rrow) != len(set(rrow)):
            return False
    #input()
    for i in range(9):
        col = [board[j][i] for j in range(9)]
        ccol = get_nums(col)
        #print(ccol)
        if len(ccol) != len(set(ccol)):
            return False
    #input()

    for x in range(1,9,3):
        for y in range(1,9,3):
            square = [board[i][j] for i in range(*bound(x)) for j in range(*bound(y))]
            ssquare = get_nums(square)
            #print(ssquare)
            if len(ssquare) != len(set(ssquare)):
                return False
    #input()
    
    return True
                
def generate_random_board(n=20):
    z = 'x'
    while True:
        start_board = [[z]*9 for _ in range(9)]
        new_values = [(rand8()+1, rand8(), rand8()) for _ in range(n)]
        for val, x, y in new_values:
            start_board[x][y] = val

        if preverify(start_board):
            return start_board

start_board = generate_random_board(30)
print("Board generated")
coordinates = [(i,j) for i in range(9) for j in range(9)]
original = Board(board=new_board(), size=9**3, not_checked=coordinates)  #New board

for row, listt in enumerate(start_board):
    for col, num in enumerate(listt):
        if num != 'x':
            original.insert(num,row,col)


#print(precheck)
print("Original Board")
original.print_board_thirds()
#original.print_board_smol()
print()

  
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
        print(f"Runtime: {duration//60} min {duration%60:.3} s\n")
        if times == 1:
            print(f"\n{len(solulu)} Solutions")
            print(f"~ {multi_count/duration:.7} boards checked per second")
            print(f"~ {multi_count:,} boards checked total")
            print(f"Clear_all calls: {clear_all_count:,}")
            print(f"Issues detected: {issues:,}")
            print("\n\n\n")
            #original.print_board_thirds()
    avg_time = total_time/times
    print(f"Average Runtime: {avg_time//60} min {avg_time%60:.3} s\n")

# for board in solulu:
#     board = [[k[0] for k in j] for j in board]
#     if not verify_board(board):
#         print("ISSUEE")

'''
for board in solulu:
  print_board_clean(board)
'''


