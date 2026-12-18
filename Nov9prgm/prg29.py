# sqrt()  function  demo  program
import  math
print(math . sqrt(25)) 
print(math . sqrt(10)) 
print(math . sqrt(6.25))  
print(math . sqrt(True)) 
#print(math . sqrt(3+4j)) 
print(math . sqrt(math . sqrt(256)))  
print(math . sqrt(math . pow(3 , 4)))  
#print(math . sqrt(-16))
#print(sqrt(49))  


'''
sqrt()  function
-------------------
1) What  does  sqrt(x)  do ?  ---> Returns  square  root  of  'x'

2) What  is  the  result  of  sqrt(9) ?  ---> 3.0  but  not  3

3) In  other  words,  sqrt()  function  returns  float  result

4) Where  is  sqrt()  function  defined ?  --->  In  math  module

5) math . sqrt(x)
    Where  is  sqrt()  function  searched ?  ---> In  math  module

6) sqrt(x)
    Where  is   sqrt()  function  searched ? ---> In  current  module  (or)  program

7) Can  sqrt(-ve  value)  be  determined ?  --->  No  and  it  leads  to  error

8) math . sqrt(math . pow(x , y));
    Which  function  is  executed  first ? ---> Inner  function  is  executed  before  outer  function
'''