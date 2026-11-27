import math
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

import time

def numpy_integrate(func, a, b, n, method):
    dx = (b-a) / n
    total = 0

    if method == 'left':
        indices = np.arange(n, dtype=float)
    elif method == 'right':
        indices = np.arange(1, n+1, dtype=float)
    elif method == 'midpoint':
        indices = np.arange(0.5, n+0.5, dtype=float)
    elif method == "trapezoid":
        indices = np.arange(1, n, dtype=float)
        total += func(a) + func(b)
        total *= dx/2

    indices *= dx
    indices += a
    indices[:] = func(indices)
        
    return total + np.sum(indices) * dx

# def jump_search(func, a, b, jump):
#     # DONT start at 0
#     sub_n = 1
#     while jump >= 1:
#         while abs(actual - numpy_mid_sum(func, a, b, sub_n)) > margin_of_error :
#             sub_n += jump
#             print(sub_n)

#         sub_n -= jump
#         jump /= 10

#     return int(sub_n + 10 * jump)
        
def integreate_mid_fast(func, a, b, n):
    dx = (b-a) / n
    mid = dx/2 + a   # mid + offset
    indices = np.arange(mid, mid + (b-a), dx, dtype=float)

    return np.sum(func(indices)) * dx

def integreate_mid_acc(func, a, b, n):
    dx = (b-a) / n
    indices = dx * np.arange(0.5, n+0.5, dtype=float) + a

    return np.sum(func(indices)) * dx
    
    
# def precise_numpy_mid_sum(func, a, b, n):
#     if a == b:
#         return 0
#     if n <= 10 ** 4:
#         return numpy_mid_sum(func, a, b, n)
#     else:
#         div = int(n / (10**4) + 1)

#         total = 0
#         splits = np.linspace(a,b,div)
#         chunk_size = n/div
#         # for k in range(len(splits)-1):
#         #     total += numpy_mid_sum(func, splits[k], splits[k+1], chunk_size)

#         for left, right in zip(splits[:-1], splits[1:]):
#             total += numpy_mid_sum(func, left, right, chunk_size)

#         return total

def accuracy(val, actual):
    return -math.log10(abs(val-actual))


# lnx 1 to 2 = 0.38629436112

actual = 0.38629436112
margin_of_error = 1e-7
a, b = 1, 2
n = 1e8




'''
for i in range(1,11):
    n = i * 10**7

    dx = (b-a) / n
    mid = dx/2 + a   # mid + offset

    start = time.perf_counter()
    indices2 = dx * np.arange(0.5, n+0.5, dtype=float) + a
    end = time.perf_counter()
    vector_time = end-start
    print(f"Vectors {vector_time} seconds")

    start = time.perf_counter()
    indices = np.arange(mid, mid + (b-a), dx, dtype=float)
    end = time.perf_counter()
    built_time = end-start
    print(f"Built in {built_time} seconds")

    

    
    print(f"{i} {vector_time/built_time}")
    print()
'''


      
# print(accuracy(mid, actual))
# print(accuracy(area, actual))



# for k splist of area n for sqrt(x)
def bounds_size(k, n):
    r = 0
    for _ in range(k):
        print(r)
        r = g(r, n)

# for sqrt(x)
def g(x, n):
    x = math.pow(x, 3/2)
    x += 1.5 * n
    x = math.pow(x, 2/3)
    return x



# split = [0]
# step = 0.001
# print(0)
# for _ in range(3):
#     t = split[-1]
#     t2 = t
#     while True:
#         d = precise_numpy_mid_sum(np.sqrt, t, t2, 1_000_000)
#         if d >= 1:
#             print(f"{t2:.3f}")
#             split.append(t2)
#             break
#         t2 += step


    

"""
a = 0
b = 1
n = 2_000_000_00
#print(actual)
total = 0
times = 1

for _ in range(times):

    start = time.perf_counter()
    num_area = numpy_rieman_mid(np.sqrt, a, b, n)
    end = time.perf_counter()
    numpy_time = end-start
    #print(f"Numpy took {numpy_time} seconds")
    #print(f"Numpy: {num_area}")

    start = time.perf_counter()
    iter_area = iter_mid_integrate(math.sqrt, a, b, n)
    end = time.perf_counter()
    iter_time = end-start
    #print(f"Iter took {iter_time} seconds")
    #print(f"Iteratively: {iter_area}")

    speed_up = iter_time / numpy_time
    #print(speed_up)
    total += speed_up

print(f"Average speed_up {total/times}")
"""



#modes = ["left", "right", "trapezoid", "midpoint"]
# for mode in modes:
#     sub_n = jump_search(np.sqrt, 0, 1, mode, 1/margin_of_error)
#     print(f"{mode:9}: {sub_n:,}")



        




