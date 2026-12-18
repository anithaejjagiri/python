# update()  method  demo program  (Home  work)
tpl = (10 , 20 , 15, 18 , 10 , 20)
s = set()
s . update(tpl)
print(len(s))#4
print(s)#{10, 18, 20, 15}
s . update(25)#errpr


'''
update()  method
--------------------
1) What  does  update(sequence)  do ?  --->  Inserts  elements  of  sequence  anywhere  in  the  set  but  not  sequence
											                         (Like  extend()  method  of  list  class)

2) Is  update(non-sequnece)  valid ?   ---> No  becoz  update()  method  expects  sequence  only

3) How  many  arguments  can  update()  method  have ?  ---> One  (or)  more
'''