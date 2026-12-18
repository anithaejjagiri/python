#  How  to  print  list  elements  in  reverse  order   without  slice
a = [25 , 10.8 , 'Hyd' , True]
print('Indexed for loop')
for i in range(len(a)-1,-1,-1):  #How   to  print  each  element  of  list  in  reverse  order  with  indexed  based  for  loop
	print(i,a[i])
#How   to  print  each  element  of  list  in  reverse  order  with  for  each  loop  (Do  not  use  2nd  variable  and  slice)
print('for each loop')
for x in reversed(a):
	print(x)