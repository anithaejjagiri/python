#  Write  a  program  to  print  tables  like  a  slide  show
#How  to  read  number  of  tables
#How  to  print  tables  1  to  'n'   with  a  time  gap  of  5  seconds


import os
import time
from prg22 import table
def table_slide(n):
	for i in range(1,n+1):
		table (i)
		time.sleep(5)
		os.system('cls')
n=int(input('enter table num:'))
table_slide(n)