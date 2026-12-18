#  Find  outputs (Home  work)
def   f1(x , a = []):
        if  a  ==  []:
                a = []
        a . append(x)
        print(a)
#end  of  the  function
print('__defaults__  :  ' , f1.__defaults__)#([],)
f1(3)#[3]
print('__defaults__  :  ' , f1.__defaults__)##([],)
f1(4 , [1 , 2 , 3])#[1,2,3,4]
print('__defaults__  :  ' , f1.__defaults__)#([],)
f1(4)#[4]
print('__defaults__  :  ' , f1.__defaults__)#([],)
f1(40 , [10 , 20 , 30])#[10,20,30,40]
print('__defaults__  :  ' , f1.__defaults__)#([],)
f1(5)#[5]
print('__defaults__  :  ' , f1.__defaults__)#([],)
f1([6 , 7 , 8])#[[6,7,8]]
print('__defaults__  :  ' , f1.__defaults__)#([],)