# https://www.youtube.com/watch?v=VxwppWrDgZM&list=WL

"""
0: 1        1x1

1: 2        1x2

2: 4        2x2

3: 6        
4: 8        2x4

5: 12
6: 16       4x4

7: 20
8: 24
9: 28
10: 32      4x8

11: 40
12: 48
13: 56
14: 64      8x8

"""

import math
import time

#Both methods ~ same speed
"""
a = i = j = k = 1
for _ in range(4):
    for _ in range(i):
        a += j
        print(f"{k}, {a}")
        k += 1
    j *= 2
    for _ in range(i):
        a += j
        print(f"{k}, {a}")
        k += 1
    i *= 2
    """

def cuts(n):
    if n < 1:
        return
    a = i = j = k = 1
    ii, jj = 0, 1
    while True:
        for _ in range(i):
            a += j
            if k == n:
                return a
            k += 1
        i += i * ii
        j += j * jj
        ii, jj = jj, ii


print(cuts(254))

l = 1311
p = int(math.log2(l+1)) - 1
p2 = 2**(p+1) - 2
g = 2**p
print(f"{p2}: {g}x{g} = {g*g}")

k = p2
a = g*g
i = j = g

ii, jj = 0, 1
for _ in range(1):
    for _ in range(i):
        print(f"{k}, {a:,}")
        a += j
        k += 1
    i += i * ii
    j += j * jj
    ii, jj = jj, ii



