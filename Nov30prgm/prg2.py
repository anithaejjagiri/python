'''
Write  a  program  to  print  tables  1 , 2 , 3 .... n   pagewise

1) What  is  to  be  printed  in  general ?  --->  Table  'i'  where  'i'  varies  from  1  to  n

2) Import   table()  function  defined  in  prog16a   but  do  not  rewrite

3) Do  not  print  all  the  tables  simultaneously
    i.e.  print  tables  one  at  a  time

How  to  read  value  of  'n'
How  to  print  tables  1  to  'n'   one  at  a  time  but  not  all  simitaneously'''

import os

from prg1 import table
def n_table(a):
	for i in range(1,a+1):
		table(i)
		os.system('pause')
		
a=int(input('enter no of tables:'))
n_table(a)