'''
(Home  work)
Repeat   previous  program  with  comprehension

Inputs :  3  and  4

Output :  [[0 , 0 , 0 , 0] , [0 , 0 , 0 , 0] , [0 , 0 , 0 , 0]]
'''

a=eval(input('enter 1: '))
b=eval(input('enter 2: '))
res=[[0]*b for i in range(a)]
print(res)