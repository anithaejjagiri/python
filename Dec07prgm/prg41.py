#  Find  outputs (Home  work)
a = [10, 20, 15, 18]
b = a  #both refer to same list
print(a  is  b) #T
print(a  ==  b) #T
b[2] = 12 
print(a)#[10, 20, 12, 18]