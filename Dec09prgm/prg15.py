'''
(Home  work)
Write  a  program  to  extract  1st  character  of  each  string  in  capital  letters  in  a  list  of  srings  without  comprehension

Let  input  be   ['hyd' , 'pune' , 'chennai' , 'vijayawada']
What  is  the  output ?  ---> ['H' , 'P' , 'C' , 'V']
'''

def first_char(a):
    res=[]
    for x in a:
        res.append(x[0].upper())
    return res
a=eval(input('enter list:'))
print(first_char(a))