# Find  outputs (Home  work)
def   f1(*a):
	print(type(a))#<class 'tuple'>
	print(a)#(25 , 10.8 , 'Hyd' , True)
def   f2(**a):
	print(type(a))#<class 'dict'>
	print(a)#{'EmpNum': 25, 'EmpName': 'Sita', 'Salary': 10000.0}
# End  of  the  function
f1(25 , 10.8 , 'Hyd' , True)
print()
f2(EmpNum = 25 , EmpName =  'Sita' , Salary = 10000.0)