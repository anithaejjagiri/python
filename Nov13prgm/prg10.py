x=eval(input("enter input1="))
y=eval(input("enter input2="))
z=eval(input("enter input3="))
max= x if x>y>z else y if y>z else z
print('max: ', max)