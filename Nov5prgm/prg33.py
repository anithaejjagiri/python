# How  to  print  dictionary  in  different  ways
a  =  {10 : 'Ramesh' ,  20 : 'Kiran' , 15 : 'Amar' , 18 : 'Sita'}
print('Dictionary  with  print  function')
print(a) #How  to  print  dictionary  with  print()  function
print('Keys  of  dictionary')
for x in a.keys(): #How  to  iterate  thru  each  key  of  dict  'a'  with  for  loop
	print(x)
print('Values  of  dictionary')
for x in a.values(): #How  to  iterate  thru  each  value  of  dict  'a'  with  for  loop
	print(x)
print('Tuples  of  dict_items   object')
for x in a.items(): #How  to  iterate  thru  each  tuple  of  dict  'a'  with  for  loop
	print(x)
print('Elements  of  each   tuple')
for x,y in a.items(): #How  to  print  elements  of  each  tuple  in  the  list  of  dict_items  object
	print(x,y,sep='...')
print('Keys  and  values  of  dictionary')
for x in a.keys(): 
	print(x,a[x],sep=':')  #How  to  print  each  key  and  corresponding  value  in  dict  'a'