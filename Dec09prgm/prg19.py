'''
Write  a  program  to  add  two  lists  of  unequal  length  without  comprehension

Let  1st  list  be  [10 , 20 , 30 , 40 , 50 , 60 , 70]  and  2nd  list  be  [100 , 200 , 300 , 400]
What  is   the  result ?  --->  [10 + 100 , 20 + 200 , 30 + 300 , 40 + 400]
'''

def add(a,b):
    res=[]
    for i in range(min(len(a),len(b))):
        res.append(str(a[i])+'+'+str(b[i]))
    return res
a=eval(input('enter list:'))
b=eval(input('enter list:'))
print(add(a,b))