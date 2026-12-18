# How  to  read  complex  input ?
x = complex(input('Enter  complex  number  :  '))
print(type(x))
print(x)


'''
Input       input() reads      complex(input())  returns
------------------------------------------------------------------------
# How  to  read  complex  input ?
x = complex(input('Enter  complex  number  :  '))
print(type(x))
print(x)


'''
'''Input       input() reads      complex(input())  returns
------------------------------------------------------------------------
3+4j         '3+4j'             3+4j
4j            '4j'               4j
j               'j'              1j
25             '25'               25+0j
10.8           '10.8'           10.8+0j
True           'True'           error
Ten             'Ten'             error
3+j4                               error
3+4i                             error
4j+3                              error
---------------------------------------------------------------------------
'''
