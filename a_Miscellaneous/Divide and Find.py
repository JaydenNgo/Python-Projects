import random
sum = 0
rep = 100
for i in range(rep):
	high = 100_000
	mid = high//2
	low = 0
	num = random.randint(1,high)
	
	count = 0
	while mid != num:
		if mid < num:
			low = mid
		 
		elif mid > num:
			high = mid
			
		mid = (low+high)//2
		count += 1
		
	sum += count
print('avg', sum/rep)

