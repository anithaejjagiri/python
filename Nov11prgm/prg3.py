# How  to  read  float  input ?
x = float(input('Enter  float  number  :  '))
print(type(x))
print(x)





'''
Input     What  does  input()   read      What  does  float(input())  return
---------------------------------------------------------------------------------------
 10.8         '10.8'                             10.8
 25            '25'                               25.0
 3+4j           '3+4j'                           error
 True            'True'                           error
-----------------------------------------------------------------------------------------
'''