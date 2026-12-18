#  *   and  **  operators  demo  program
a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
b = {*a}#{10,20,15,18}
print(b)#
print(type(b))#<Class 'set'>
c = {**a}
print(c)#{10: 'Rama', 20: 'Sita', 15: 'Rajesh', 18: 'Kiran'}
print(type(c))#<class 'dict'>
print(a   is   c)#F
print(a  ==   c)#T