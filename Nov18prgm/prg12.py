
n=21
while n>1:
	pick=int(input('How many matchsticks would you like to pick(1,2,3 or 4) ? :'))
	while pick<1 or pick>4:
		pick=int(input('Input cannot be >4 nor <1, Reenter: '))
	print(f"'computer picks {5-pick} matchsticks'")
#print('Input cannot be >4 nor <1, Reenter: ')
	n=n-5
print('you have lost the game and computer wins')