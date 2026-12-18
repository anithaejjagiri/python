# Find  outputs
def  f1(a , b , c = 25 , d = 'Hyd' , e = [10 , 20 , 30] , f = (40 , 50 , 60)):
        pass
def   f2(x , y , z):
	pass
def   f3(x , y , z = 10.8):
	pass
#End of the function
print(f1 . __defaults__)#(25,'HYD',[10,20,30],(40,50,60))
print(type(f1 . __defaults__))#<class 'tuple'>
print(f2 . __defaults__)#none
print(type(f2 . __defaults__))# < class 'nonetype'>
print(f3 . __defaults__)#(10.8,)