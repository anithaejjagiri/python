# Find  outputs  (Home  work)
s = {'Hyd',  25,  True,  10.8 }
print(s) #{'Hyd',  25,  True,  10.8 }
a , *b = s
print(a)#Hyd
print(b)#[10.8, 'Hyd', True]
print(type(b))#<class 'list'>