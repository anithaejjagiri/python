# Find  output (Home  work)
def     f1(x , a = []):
        if   a == []:
                a = []
        for  i   in   range(x):
                a . append(i * i)
        return  a
# End  of  the  function
print(f1(3))#[0,1,4]
print(f1(4 , [10 , 20 , 15 , 18]))#[10 , 20 , 15 , 18,0,1,4,9]
print(f1(5))#[0, 1, 4, 9, 16]
print(f1(a = [100 , 200 , 300],   x = 6 ))#[100, 200, 300, 0, 1, 4, 9, 16, 25]
print(f1(6))#[0, 1, 4, 9, 16, 25]

