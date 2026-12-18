'''
(Home  work)
Write  a  program  to  create  a  dictionary  with  emp  names  and  salaries

Hint:  Append  each  emp  name  and  salary  to  dictionary  'a'
'''
def  create_dict(n):
	a={}
	for i in range(n):
		emp_name=input('enter name:')
		emp_salary=float(input('enter salary:'))
		a.update({emp_name:emp_salary})
	return a
n=int(input('enter a num:'))
print(create_dict(n))
	