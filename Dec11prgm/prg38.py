# union()  method  demo  program
a = {10 , 20 , 30 , 40}
b = {30 , 40 , 50 , 60}
c = a . union(b)
print(c)#{10,20,30,40,50,60}
print(type(c))#<class 'set'>
d = a | b
print(d)#{10,20,30,40,50,60}
print(type(d))#<class 'set'>
print(c  is  d)#F
print(c  ==  d)#T
print(a + b)#E


'''
union()  method
------------------
1) What  does  a . union(b)  do ?  ---> Concatenates  sets  'a'  and  'b'  to  form  a  new  set   and  returns  the  new  set

2) a . union(b)
    Is  set  'a'   modified ?  --->  No  becoz  results  are  stored  in  a  new  set

3) Is  set . union(list)  valid  ?  ---> Yes  becoz  argument  of  union()  method  can  be  any  sequence  but  not  necessarily  set

4) What  is  another  way  to  concatenate  two  sets ?  ---> a | b

5) Is  set + set  valid ?  --->  No  becoz  sets  can  not  be  concatenated  with  +  operator

6) Is  set | list  valid ?  --->  No  becoz  operands  of  |  operator  should  be  either  sets  (or)  dictionaries

7) Is  list . union(set)  valid ?  ---> No  becoz  list  class  does  not  have  union()  method  
'''