
'''units = int(input("Enter units: "))

match units:
    case u if u < 100:
        bill = u * 3

    case u if u < 200:
        bill = 100 * 3 + (u - 100) * 3.5

    case u if u < 400:
        bill = 100 * 3 + 100 * 3.5 + (u - 200) * 4

    case u if u < 700:
        bill = 100 * 3 + 100 * 3.5 + 200 * 4 + (u - 400) * 4.5

    case _:
        bill = 100 * 3 + 100 * 3.5 + 200 * 4 + 300 * 4.5 + (u - 700) * 5

print("Bill amount =", bill)'''



units=int(input('Enter units:'))
match units//100:
	case 0 :
		bill=units*3.00
	case 1:
		bill=100*3.00+(units-100)*3.50
	case 2|3:
		bill= 100 * 3 + 100 * 3.5 + (units - 200) * 4.00
	case 4|5|6:
		bill = 100 * 3 + 100 * 3.5 + 200 * 4 + (units- 400) * 4.5
	case _:
		 bill = 100 * 3 + 100 * 3.5 + 200 * 4 + 300 * 4.5 + (units- 700) * 5
		
print('bill: ',bill)		
