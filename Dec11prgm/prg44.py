'''
(Home  work)
Write  a  program  to  remove  duplicate  characters  of  the  string  using  set

1) Let  input  be   Rama  Rao
    What  is  the  output  ? ---> Ram<space>o

2) Both  input  and  output  are  strings

3) How  to  convert  string  to  set  ?  ---> set(string)
    How  to  convert  set  to  string ?  ---> '' . join(set)

4) What  is  the  result  of  str({'H' , 'y' , 'd'})  ? ---> "{'H' , 'y' , 'd'}"  but  not  'Hyd'
'''

def f1(a):
    return ''.join(set(a))
a=input('enter str: ')
print(f1(a))

     