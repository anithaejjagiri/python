try:
	n = int(input("Enter a digit (0-9) : "))
	d = ['Zero','One','Two','Three','Four','Five','Six','Seven','Eight','Nine']
	if 0 <= n <= 9:
		print(d[n])
	else: 
		print("Invalid")
except:
	print("input should be int")

	