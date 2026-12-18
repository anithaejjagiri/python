'''
(Home  work)
Repeat   previous  program  with  comprehension

Input1 : [10 , 20 , 30 , 40 , 50 , 60 , 70]
Input2 :  [100 , 200 , 300 , 400]
Output :  [110 , 220 , 330 , 440]
'''

a=eval(input('input'))
b=eval(input('input2'))
res=[a[i]+b[i] for i in range(min(len(a),len(b)))]
print(res)