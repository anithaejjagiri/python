#  Find  outputs  (Home  work)
a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
b = {**a}#{10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
print(b)
print(a  is  b)#F
print(a  ==  b)#T
c = a
print(a  is   c)#T
print(a  ==  c)#T