#  pop()  method  demo  program
a = [10 , 20 , 15 , 18 , 12]
print(a . pop(2))#15
print(a)#[10,20,18,12]
print(a . pop(len(a)))#error
print(a . pop(-3))#
print(a)#15
print(a . pop(-4))#error
print(a . pop())#12
print(a)
b = []
b . pop()



'''
pop()   method
------------------
1) What  does  pop(index)  do ?  ---> Removes  element  at  the  specified  index
																			and 
														 returns  the  deleted   element

2) What  does  pop(invalid-index)  do  ?  ---> Raises  IndexError

3) What  does  pop(No-args)  do ?  --->  Removes  last  element  of  the  list 
																			and 
															   returns  the  deleted  element

4) How  many  arguments  can  pop()  method  have ?  ---> 1  (or)  0

5) What  does  pop(No-args)  do  when  list  is  empty ?  ---> Raises  error

6) del  list[index]
    list . pop(index)
    What  is  the  difference ?  ---> del  operator  removes  element  but  does  not  return  the  deleted  element
											            whereas  pop()  method  not  only  deletes  element  but  also  returns  the  deleted  element
'''