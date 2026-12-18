''' (Home  work)
Write  a  program  to  convert  a  string  to  dictionary

Input :  "Emp no = 25 , Emp name = Rama  Rao , sal = 10000.0 , gender = m"

What  is  the  output ?  --->  {Emp no : 25 , Emp name  :  Rama Rao , sal : 10000.0 , gender : m}

Hint :  Use  split()  method  twice
'''
def  str_to_dict(a):
    b=a.split(',')
    c={}
    for i in b:
        d=i.split('=')
        c.update({d[0]:d[1]})
    return c
	  
a=input('enter:')
print(str_to_dict(a))
