# What  is  the  advantage  of  eval(input()) ?
x = eval(input('Enter  any  input  :  '))
print(type(x))
print(x)


'''
Input                             input() reads                     eval(input())  returns
--------------------------------------------------------------------------------------
  25                               '25'                               int 25
  10.8                              '10.8'                            float 10.8
  3+4j                              '3+4j'                           complex 3+4j
  False                             'False'                           False
  None                                'None'                          None
  Hyd                                 hyd                             error
  'Hyd'                               'hyd'                           hyd
  [25 , 10.8 , 'Hyd']
---------------------------------------------------------------------------------------------'''