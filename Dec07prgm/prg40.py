# copy()  method  demo program  (Home  work)
a = [10 , 20 , 15 , 18]
b = a . copy()
print(b)#[10, 20, 15, 18]
print(a  is  b)#F because it check references
print(a  ==  b)#T check elements
c = a[:]#[10, 20, 15, 18]
print(c)#
print(a  is  c)#F
print(a  ==  c)#T
d = a
print(d)
print(a  is  d)#F
print(a  ==  d)#T


'''
copy()  method
------------------
1) What  does  copy()  method  do ? ---> Returns  a  new  list  with  same  elements 

2) b = a . copy()
    What  is  another  way  to  copy  list  elements  to  another list ?  ---> b = a[:]
'''