# discard()  method  demo  program (Home  work)
a = {25 , 10.8 , 'Hyd' , True}
print(a)#{25 , 10.8 , 'Hyd' , True}
a . discard('Hyd')
print(a)#{25 , 10.8 , True}
a . discard('Sec')
print(a)#{25 , 10.8 ,True}
a . remove('Sec')#error


'''
discard()  method
---------------------
1) What  does  discard(x)  do ?  ---> Removes  'x'  from  the  set

2) What  does  discard(Invalid-element)  do ?  ---> Nothing

3) In  other  words,  discard(invalid-element)  does  not  raise  error  nor  performs  deletion
'''