coordinates = []
standards = []

with open("Sudoku/coordinates.txt") as coord_file, open("Sudoku/standard.txt") as standard_file:
    for _ in range(12):
        next(coord_file)
        next(standard_file)
    ind = 13
    for x,y in zip(standard_file, coord_file):
        x = x.strip()
        y = y.strip()
        
        if x != y:
            print(f"x x x | {y} {ind}, {ind-13}")
            ind += 1
            t = next(coord_file).strip()
            print(f"{x} | {t} {ind}, {ind-13}")
            ind += 1
            input()
        else:
            print(f"{x} | {y} {ind}, {ind-13}")
            ind += 1
        






