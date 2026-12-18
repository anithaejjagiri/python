# Default  arguments  demo  program
def   add(a  , b = 20 , c = 30):
        return   a + b + c
#end  of  the  functiom
print(add(100))#100+20+30
print(add(100 , 200))#100+200+30
print(add(100 , 200 , 300))#100+200+300
print(add(100 , c = 200))#100+20+200
print(add(c = 100 , b = 200 , a = 300))#300+200+100
print(add(c = 100 , a = 200))#200+20+100
#print(add())#error arg a is missing
#print(add(a = 100 , 200))#error  positional argument follows keyword argument 
#print(add(100 ,  , 300))#error missing arg bw 2 commas
#print(add(100 ,  b , 300))#error there is no value of b variable 
                           #A parameter defined in a function header is available inside that function, not automatically outside it.