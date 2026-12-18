# Find  outputs(Home  work)
#def  add(a = 10 , b , c):#error
 #       pass
def  add( * , a = 10 , b , c ):
        return  a + b + c
# End  of  the  function
print(add(a = 30 , b = 40 , c = 50))#120
print(add(b = 60 , c = 70))#140
print(add(c = 80 , b = 90 , a = 100))#270
#print(add(c = 25 , a = 43))#error
#print(add(1 , 2 , 3))#error
#def  add(a , b = 10 ,  c ,  * , d  , e = 20 , f):#error
#		pass