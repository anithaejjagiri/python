#  bool()  function  demo  program
print(bool(0)) 
print(bool(10)) 
print(bool(-25)) 
print(bool(0.0))
print(bool(0.1))  #  True
print(bool(0 + 0j))
print(bool(10 + 20j))
print(bool(-15j))
print(bool('False'))  #  True
print(bool(''))
print(bool('Hyd'))
print(bool(' '))
print(bool('True'))



'''
bool()  function
------------------
1) What  does  bool(x)  do  ?  ---> Converts  object  'x'  to  True / False

2) Is  0  True  (or)  False ? ---> False
    What  about  non-zero ?  ---> True

3) Is  ''(i.e.  Empty  string)  True  (or) False ?  ---> False
    What  about  non-empty  string ?  --->	 True

4) When  is  x + yj  treated  as  False ?  ---> When  both  'x'  and  'y'  are  zeroes
     When  is  x + yj  treated  as  True ?  --->  When  either  'x'  is   non-zero  (or)  'y'  is  non-zero
'''