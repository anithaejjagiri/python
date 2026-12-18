x=int(input("enter 1st value:"))
y=int(input("enter 2nd value:"))
print(f'before swap: x={x} and y={y}')
x=x+y #25+10
y=x-y #35-10
x=x-y #35-25
print(f'after swap: x={x} and y={y}')