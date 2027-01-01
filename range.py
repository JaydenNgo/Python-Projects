import time



range9= (0,1,2,3,4,5,6,7,8)
sums = 0
n = 1_000_000

start = time.perf_counter()

for _ in range(n):
    for i in range(9):
        sums += 1

print(time.perf_counter() - start)


start = time.perf_counter()

for _ in range(n):
    for i in range9:
        sums += 1

print(time.perf_counter() - start)
