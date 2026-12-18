# Positional  only  arguments  demo  program
def   f1(a , b , /):
        print(F'a  :  {a}  \t  b  :  {b}')
# End  of   the  function
f1(10 , 20)
#f1(a = 30 ,  b = 40)#error
#f1(50 , b = 60)#error
#f1(a = 70 , 80)#error