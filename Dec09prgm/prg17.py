'''
Write  a  program  to  append  each  word  of  the  sentence  and  its  length  to  a  list
(word  should  be  in  capital  letters)  without  comprehension

Let  input  be   hyd  is  green  city
What  is  the  output ?  --->  [['HYD' , 3] , ['IS' , 2] , ['GREEN' , 5] , ['CITY', 4]]
'''
def f1(a):
    c=a.split()
    res=[]
    for x in c:
        res.append([x.upper(),len(x)])
    return res
a=input('enter input:')
print(f1(a))
