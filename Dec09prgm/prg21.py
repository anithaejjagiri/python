'''
Write   a  program  to  initialize  a  nested  list  with  zeroes  without  comprehension

Let inputs  be  3  and  4
What  is  the  output ?  --->  [[0 , 0 , 0 , 0] , [0 , 0 , 0 , 0] , [0 , 0 , 0 , 0]]

Hint:  Use  repetition  operator  *
'''
def f1(a,b):
    res=[]
    for i in range(a):
        res.append([0]*b)

    return res
a=eval(input('enter 1: '))
b=eval(input('enter 2: '))
print(f1(a,b),end='\t')