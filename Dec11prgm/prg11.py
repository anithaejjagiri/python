# index()  and  count()  methods  demo  program   (Home  work)
#a = (10 , 20 , 15 , 12 , 14 , 15 , 18 , 19 , 15 , 12 , 25)
#     0    1      2     3    4     5     6    7     8    9    10
#How  to  print  index  of  each  15  in  tuple  'a'  and  also  print  number  of  times  15  is  in  the  tuple
def f1(a):
    x=()
    for i in range(len(a)):
        if a[i]==15:
            x+=(i,)
    print(a.count(15))
    print(x)

a = (10 , 20 , 15 , 12 , 14 , 15 , 18 , 19 , 15 , 12 , 25)
f1(a)    
