'''  (Home  work)
Slice  demo  program
0      1       2        3      4       5       6       7
R      a      m        a               R       a       o
-8    -7     -6      -5     -4      -3     -2      -1
'''
a = 'Rama Rao'
print(a [ : 7 : 2])#Rm a
print(a [ : 7])#Rama ra
print(a [2 : 4])#ma
print(a [2 : ])#ma Rao
print(a [ : 4 ])#Rama
print(a [ : : 2])  #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
print(a [-6 : -1])#ma Ra
print(a [-6 : ])#ma Rao
print(a [: -4 : -1])#oaR
print(a [-3 : -1])#Ra
print(a [-3 : ])#Rao
print(a [ : : ])#Rama Rao
print(a [ : ])#Rama Rao
print(a [ : : -1])#oaR amaR
print(a [ : : -2])  #  a[-1 : -9 : -2]  --->  string  from  indexes  -1   to  -8  in  steps  of   -2  i.e. oRaa
print(a [ -2 : : -2])#a mR
print(a [2 : 8])#ma Rao
print(a [2 : 8 : -1])#
print(a [ : -6 : -1])#oaR a
print(a [2 : -3])#ma 
print(a [1 : 6 : 2])#aaR
print(a [ : -5 : -5])#o
print(a [2 : -5])#m
print(a [2 : -5 : 2])#m
print(a [ : 0 : -1])#oaR ama
print(a [-5 : 0 : -2])#aa