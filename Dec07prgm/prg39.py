# index()  method  demo  program  (Home  work)
a = [10 , 20 , 15 , 12 , 14 , 15 , 18 , 19 , 15 , 12 , 25]
#     0     1     2    3    4     5    6    7     8    9    10
try:
	i = a . index(15)
	while  True:
		print(i)#2,3,5
		i = a . index(15 , i + 1)
except:
	print(F'15  is  found  {a . count(15)}  times ')#3times


'''
index()  method
-------------------
1) What  does  index(x)  do ?  --->  Returns  index  of  'x'  in  the  list

2) What  does  index(invalid-element)  do  ?  ---> Raises  an  error  but  does  not  return  -1

3) list . index(x , i)
    list . index(x)
    What  is  the  difference  ?  --->	 list . index(x , i)  searches  for  'x'  from  index  'i'  of  the  list  but
										                list . index(x)   searches  for  for  'x'  from  index  0  of  the  list


Note:
1) What  are  the  four  search  methods  in  str  class  ---> find() , rfind() , index() , rindex()

2) What  is  the  only  search  method  in  list  class  ---> index()
'''