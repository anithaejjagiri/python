# Tuple  Comprehension
g = (x * x   for   x   in   range(5)) 
print(type(g)) #<class 'generetor'>
print(g)  #
print(*g)# 0 1 4 9 16
t = tuple(x * x   for   x   in   range(5)) 
print(t) #(0, 1, 4, 9, 16)
print(type(t))#<class 'tuple'>