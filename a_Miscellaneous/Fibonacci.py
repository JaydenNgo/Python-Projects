import math

phi = (1 + math.sqrt(5)) / 2

def fib():
	x = 0
	y = 1
	while True:
		yield x
		x,y = y,x+y
		print(y/x)

for i in fib():
	if i >= 10**27:
		break
	print(i)

print(f"Phi: {phi}")