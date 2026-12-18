#Find  outputs (Home  work)
def   f1(a = 25  , *b):
        print(F'a : {a}  \t   b  :  {b} ')
# End  of  the  function
f1(10 , 20 , 30 , 40)# a:10		b:(20 , 30 , 40)
f1(50 , 60)#a:50	b:60,
f1(70)#a:70	b:()
f1(a = 80)#a:80	b:()
#f1(b = (10 , 20 , 30) , a = 40)#error *b accepts PA only
f1()#a:25	b:()
#f1(a = 10 , (20 , 30 , 40))#error PA follows KA
#f1(25 , b = (10 , 20 , 30))#error
#f1(25 , a = (10 , 20 , 30))#error
f1((10 , 20 , 30) , 10 , 20 , 30)#a=((10, 20, 30)	b = (10, 20, 30)
#f1(a = (10 , 20 , 30) , 10 , 20 , 30)#error