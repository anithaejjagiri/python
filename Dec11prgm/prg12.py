#  How  to  modify  an  element  of  tuple ?    (Home  work)
a  =  10 ,  20 ,  30 ,   40 ,  50
#     0      1       2       3      4
#a[2] = 35#error
print(a)#(10, 20, 30, 40, 50)
print(id(a))
print(a[:2]+(35,)+a[3:])#How  to  modify  30  in  tuple  to  35
print(a)#(10, 20, 35, 40, 50)
print(id(a))#