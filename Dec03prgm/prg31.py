'''
Write  a  program  to  determine  user  input  is  alphabet , digit , white space  or  special  character

1) What  are  the  three  outputs  if  input  is  'A' ?  ---> Alphanumeric  character , Alphabet character , Upper case  alphabet

2) What  are  the  three  outputs  if  input  is  'a' ?  ---> Alphanumeric  character , Alphabet character , lower case  alphabet

3) What  are  the  two  outputs  if  input  is  '7' ?  ---> Alphanumeric  character , digit  character

4) What  is  the  output  if  input  is  '$' ?  ---> Special  character

5) What  is  the  output  if  input  is  <spacebar> ?  ---> White  space

6) What  is  the  output  if  input  is  <tab>  key ?  ---> White  space

7) What  is  the  output  if  input   is   <enter>   key ?  ---> White  space
'''

def fl(a):
    if a.isupper():
        print('Alphanumeric character\nAlphabet character\nnupper case alphabet')
    elif a.islower():
        print('Alphanumeric character\nAlphabet character\nlower case alphabet')
    elif a.isdigit():
        print('Alphanumeric character\ndigit character')
    elif a.isspace() or a=='':
        print('White space')
    else:
        print('Special character')
	
a = input("Enter a single character: ")

fl(a)

		