x=int(input("enter 1st value:"))
y=int(input("enter 2nd value:"))
print(f'before swap: x={x} and y={y}')
x=x*y 
y=x//y
x=x//y 
print(f'after swap: x={x} and y={y}')