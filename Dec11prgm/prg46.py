'''
Write  a  program  to   obtain  common  elements  between  two  lists  using  sets

1) Let  1st  list  be  [10 , 20 , 30 , 40 , 50 , 60]  and  2nd  list  be  [30 , 40 , 70 , 80 , 20]
    What  is  the  output ?  ---> [20 , 30 , 40]

2) Both  input  and  output  are  lists
'''
def common_elements(a , b):
	#How  to  return  list  with  common  elements  of  lists  'a'  and  'b'
    a=set(a)
    b=set(b)
    return list(a.intersection(b))
# End  of  the  function
a=eval(input('enter :'))
b=eval(input('enter: '))
print(common_elements(a,b))