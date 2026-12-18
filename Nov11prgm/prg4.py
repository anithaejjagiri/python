# Identify  the   issue ?
x = bool(input('Enter  Boolean  input  :  '))
print(type(x))
print(x)


'''
Input           input()  reads     bool(input())  returns
--------------------------------------------------------------------------
 True            'True'             True   bool
 False            'False'            True
 <Enter key>                         False
 25                '25'              True
 10.8               '10.8'           True 
 Hyd               'Hyd'              True
 <Space  bar>        ''                True
-----------------------------------------------------------------------------------
'''