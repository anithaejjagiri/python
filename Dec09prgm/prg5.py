#  How  to  print  nested  list  in  differnent  ways
a = [[10 , 20] , [30 , 40 ,  50] , [60 , 70 , 80 , 90]]
print('Nested list  with  print function')
print(a)
print('Each  inner  list   of   outer  list  without  indexes')
print(a[0])
print(a[1])
print(a[2])

#How  to  print  each  inner  list  of  list  'a'  without  using  indexes  (with  for  loop)
print('Elements  in  the  form   of  matrix   without  using  indexes')
for x in a:
    print(x)
#How  to   print  elements  of  each  inner  list  without  using  indexes  in  matrix style  (with  nested  loop)
print('Elements  in  the  form   of  matrix  using  indexes')
for row in a:
        for item in row:
            print(item,end='\t')
        print()
#How  to   print  elements  of  each  inner  list  using  indexes  in  matrix style (with  nested  loop)
print( 'elements  of  each  inner  list  using  indexes  in  matrix style (with  nested  loop')
for i in range(len(a)):
      for j in range(len(a[i])):
            print(a[i][j],end='\t')
      print()
