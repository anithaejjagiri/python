'''
Write  a  function  to  determine  average  of  arguments  passed  to  the  function (Home  work)
tpl = (10 , 20 , 15 , 18)
sum(tpl) = 10 + 20 + 15 + 18 = 63
'''
def  avg(*a):
	return sum(a)/len(a)
	            #Write  code  to  return  average  of  arguments  passed  from  the  function  call  (single  line)
# End  of  the  function
print(avg(10 , 20 , 15 , 18))  #  (10 + 20 + 15 + 18) / 4
print(avg(25 , 10.8 , True))
print(avg(10.8 , 20.6 , 15.2 , 14.9 , 9.8))
#print(avg())
print(avg(25))
print(avg(3 + 4j , 5 + 6j))
tpl = (10 , 20 , 15 , 18)
print(avg(tpl))