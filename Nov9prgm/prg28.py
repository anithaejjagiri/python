# pow()  function  demo  program
import  math
print(math . pow(2 , 3))
print(math . pow(-2 , -3))
print(math . pow(10 , -2))
print(math . pow(4 , math . pow(3 , 2)))




'''
pow()  function
-----------------
1) What  does  pow(a , b)  do ?  ---> Returns  a ^ b

2) What  is  the  result  of  pow(5 , 2) ?  ---> 25.0  but  not  25

3) In  other  words,  pow()  function  returns  float  result

4) Where  is  pow()  function  defined ?  ---> In  math  module

5) What  are  the  two  ways  to  obtain  a ^ b ? --->  a ** b  and  pow(a , b)

6) How  to  call  function  of  a  module ?  --->  module . function(args)

7) Can  a  module  be  used  without  import ?  ---> No

8) What  is  the  pre-requisite  to  use  a  module ?  ---> It  needs  to  be  imported

9) pow(a , pow(b , c))
    What  is  a  nested  call ?  --->  A  function  call  inside  another  function  call					
    Which  call  is  executed  first ?  --->	Inner  call  is  executed  before  outer  call
    What  is  the  result  ?  ---> a ^ b ^ c	

10) math . pow(a , b , c)
      Is  it  valid ?  ---> No  becoz  pow()  function  expects  2-args  but  3-args  are  passed
'''